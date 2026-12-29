"""Rasterize exceptionally dense vector outlines without font-engine limits.

Cairo 1.18.0 is the pinned Linux reference renderer. Other families retain their
existing FreeType path. The A8 surface preserves transparent antialiased ink.
"""
import ctypes
import ctypes.util
import sys
from functools import lru_cache
from pathlib import Path

from fontTools.pens.basePen import BasePen
from fontTools.svgLib.path import parse_path
from PIL import Image


def renderer_path():
    if sys.prefix != sys.base_prefix:
        local = Path(sys.prefix) / 'lib' / 'font-revival' / 'libcairo.so.2'
        if local.is_file():
            return str(local)
    return ctypes.util.find_library('cairo')


@lru_cache(maxsize=1)
def cairo():
    file = renderer_path()
    if not file:
        raise RuntimeError('Dense-outline rasterization requires Cairo 1.18.0 (libcairo2).')
    # Load the matching pixel backend before Cairo resolves its shared libraries.
    pixman = Path(file).with_name('libpixman-1.so.0')
    backend = ctypes.CDLL(str(pixman)) if pixman.is_absolute() and pixman.is_file() else None
    lib = ctypes.CDLL(file)
    lib._pixel_backend = backend
    ptr, integer, real = ctypes.c_void_p, ctypes.c_int, ctypes.c_double
    signatures = {
        'cairo_version_string': (ctypes.c_char_p, []),
        'cairo_image_surface_create': (ptr, [integer, integer, integer]),
        'cairo_image_surface_get_data': (ptr, [ptr]),
        'cairo_image_surface_get_stride': (integer, [ptr]),
        'cairo_create': (ptr, [ptr]), 'cairo_status': (integer, [ptr]),
        'cairo_status_to_string': (ctypes.c_char_p, [integer]),
        'cairo_translate': (None, [ptr, real, real]),
        'cairo_scale': (None, [ptr, real, real]),
        'cairo_set_source_rgba': (None, [ptr, real, real, real, real]),
        'cairo_move_to': (None, [ptr, real, real]),
        'cairo_line_to': (None, [ptr, real, real]),
        'cairo_curve_to': (None, [ptr, real, real, real, real, real, real]),
        'cairo_close_path': (None, [ptr]), 'cairo_fill': (None, [ptr]),
        'cairo_surface_flush': (None, [ptr]), 'cairo_destroy': (None, [ptr]),
        'cairo_surface_destroy': (None, [ptr]),
    }
    for name, (result, args) in signatures.items():
        function = getattr(lib, name); function.restype = result; function.argtypes = args
    if lib.cairo_version_string() != b'1.18.0':
        raise RuntimeError('Use pinned Cairo 1.18.0 for repeatable dense-outline PNGs.')
    return lib


def rasterize(svg, width, height, scale, origin=(0, 0)):
    lib = cairo()
    surface = lib.cairo_image_surface_create(2, width, height)  # A8
    context = lib.cairo_create(surface)
    try:
        lib.cairo_translate(context, *origin)
        lib.cairo_scale(context, scale, -scale)
        lib.cairo_set_source_rgba(context, 1, 1, 1, 1)

        class Pen(BasePen):
            def _moveTo(self, p): lib.cairo_move_to(context, *p)
            def _lineTo(self, p): lib.cairo_line_to(context, *p)
            def _curveToOne(self, a, b, c): lib.cairo_curve_to(context, *a, *b, *c)
            def _closePath(self): lib.cairo_close_path(context)
            def _endPath(self): pass

        parse_path(svg, Pen(None))
        lib.cairo_fill(context)
        status = lib.cairo_status(context)
        if status:
            raise ValueError(lib.cairo_status_to_string(status).decode())
        lib.cairo_surface_flush(surface)
        stride = lib.cairo_image_surface_get_stride(surface)
        address = lib.cairo_image_surface_get_data(surface)
        data = ctypes.string_at(address, stride * height)
        return Image.frombytes('L', (width, height), data, 'raw', 'L', stride)
    finally:
        lib.cairo_destroy(context)
        lib.cairo_surface_destroy(surface)
