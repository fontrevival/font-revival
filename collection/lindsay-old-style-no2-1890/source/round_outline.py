"""Smooth scanned edges of fully round historical sorts in font units."""
from bisect import bisect_right
from math import ceil, dist

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.transformPen import TransformPen


def bezier_point(nodes, t):
    while len(nodes) > 1:
        nodes = [tuple(a * (1-t) + b*t for a, b in zip(left, right))
                 for left, right in zip(nodes, nodes[1:])]
    return nodes[0]


def contour_points(contour):
    vertices = []
    for command, args in contour:
        if command == "moveTo":
            vertices.append(args[0])
        elif command == "lineTo":
            vertices.append(args[0])
        elif command == "curveTo":
            nodes = [vertices[-1], *args]
            vertices.extend(bezier_point(nodes, i/12) for i in range(1, 13))
    if vertices[0] != vertices[-1]:
        vertices.append(vertices[0])
    return vertices


def smooth_rounds(original, output):
    """Fit a smooth periodic cubic through the measured contour path."""
    measured = BoundsPen(None)
    original.replay(measured)
    fitted = RecordingPen()
    contour = []
    for command, args in original.value:
        contour.append((command, args))
        if command != "closePath":
            continue
        points = contour_points(contour)
        contour = []
        positions = [0.]
        for left, right in zip(points, points[1:]):
            positions.append(positions[-1] + dist(left, right))
        length = positions[-1]
        if length < 200:
            continue

        def sample(position):
            position %= length
            index = bisect_right(positions, position) - 1
            k = (position - positions[index]) / (positions[index+1] - positions[index])
            return tuple(a + (b-a)*k for a, b in zip(points[index], points[index+1]))

        count = max(8, ceil(length / 95))
        interval = length / count
        nodes = []
        for i in range(count):
            around = [sample(i * interval + d*17) for d in range(-2, 3)]
            nodes.append(tuple(sum(v * k for v, k in zip(axis, [1, 4, 6, 4, 1])) / 16
                               for axis in zip(*around)))
        fitted.moveTo(nodes[0])
        for i, (x, y) in enumerate(nodes):
            prev = nodes[i-1]
            at = nodes[(i+1) % count]
            follow = nodes[(i+2) % count]
            left = (x + (at[0]-prev[0])/6, y + (at[1]-prev[1])/6)
            right = (at[0] - (follow[0]-x)/6, at[1] - (follow[1]-y)/6)
            fitted.curveTo(left, right, at)
        fitted.closePath()

    limits = BoundsPen(None)
    fitted.replay(limits)
    x0, y0, x1, y1 = measured.bounds
    a0, b0, a1, b1 = limits.bounds
    x_scale = (x1-x0) / (a1-a0)
    y_scale = (y1-y0) / (b1-b0)
    transform = (x_scale, 0, 0, y_scale, x0 - x_scale*a0, y0 - y_scale*b0)
    fitted.replay(TransformPen(output, transform))
