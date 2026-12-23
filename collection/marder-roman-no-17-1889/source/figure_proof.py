"""Reproduce the figure comparison using the installed OpenType substitutions."""
from pathlib import Path

from fontTools.pens.reportLabPen import ReportLabPen
from fontTools.ttLib import TTFont
from reportlab.graphics import renderPDF
from reportlab.graphics.shapes import Drawing
from reportlab.lib import colors
from reportlab.pdfgen.canvas import Canvas
import uharfbuzz as hb


def proof():
    family = Path(__file__).resolve().parents[1]
    path, = (family / "fonts").glob("*.otf")
    face = hb.Face(path.read_bytes())
    font = hb.Font(face)
    master = TTFont(path)
    glyphs = master.getGlyphSet()
    canvas = Canvas(str(family / "specimens" / "figure-styles.pdf"),
                    pagesize=(842, 595), invariant=1)
    canvas.setTitle("Marder Roman No. 17 1889 | Figures")
    canvas.setAuthor("Harold Lehmann")
    canvas.setFillColor(colors.HexColor("#171410"))
    canvas.setFont("Helvetica", 13)
    canvas.drawString(42, 550, "Marder Roman No. 17 1889    /    Figures")
    canvas.setFont("Helvetica", 9)
    canvas.drawRightString(800, 550, "Marder, Luse & Co.    /    Chicago")

    def line(text, features, x, y, size):
        buffer = hb.Buffer()
        buffer.add_str(text)
        buffer.guess_segment_properties()
        hb.shape(font, buffer, features)
        scale = size / face.upem
        origin = x
        for info, pos in zip(buffer.glyph_infos, buffer.glyph_positions):
            pen = ReportLabPen(glyphs)
            glyphs[master.getGlyphName(info.codepoint)].draw(pen)
            pen.path.strokeColor = None
            pen.path.fillColor = colors.HexColor("#171410")
            canvas.saveState()
            canvas.translate(x + pos.x_offset * scale, y + pos.y_offset * scale)
            canvas.scale(scale, scale)
            drawing = Drawing(face.upem, face.upem)
            drawing.add(pen.path)
            renderPDF.draw(drawing, canvas, 0, 0)
            canvas.restoreState()
            x += pos.x_advance * scale
        return x - origin

    for i, (label, feature) in enumerate((
            ("Regular", ""), ("Skeleton", "ss01"), ("Three-fifths", "ss02"))):
        top = 500 - 145 * i
        canvas.setFont("Helvetica", 11)
        canvas.drawString(42, top, label)
        canvas.setFont("Helvetica", 9)
        canvas.drawRightString(800, top, feature or "Default")
        canvas.setStrokeColor(colors.HexColor("#b8ac97"))
        canvas.setLineWidth(0.6)
        canvas.line(42, top - 9, 800, top - 9)
        options = {feature: True} if feature else {}
        assert line("$1234567890", options, 42, top - 96, 87) < 605
        for j, price in enumerate(("$17.54", "$28.63", "$90.12")):
            assert line(price, options, 663, top - 42 - 32 * j, 31) < 137

    canvas.setFont("Helvetica", 9)
    canvas.drawString(42, 42, "Abridged Specimen Book, 1889, pp. 12-13 and 17-18.")
    canvas.drawRightString(800, 42, "Printers' Purchasing Guide, 1890, pp. 182-183 and 191.")
    canvas.save()
    master.close()


if __name__ == "__main__":
    proof()
