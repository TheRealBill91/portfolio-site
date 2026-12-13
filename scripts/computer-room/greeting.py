"""Build the room's hand-lettered WOFF2 with fonttools and brotli."""
from pathlib import Path

from fontTools.fontBuilder import FontBuilder
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.svgLib.path import parse_path

# Advance and SVG outline, drawn on a 128-unit em with the baseline at y=100.
letters = {
    ".notdef": (64, ""),
    " ": (28, ""),
    "H": (101, """
        M3 34 Q-1 27 18 16 C30 9 45 9 40 24 L38 23 L39 26 L21 69
        Q37 63 57 61 C70 33 88 -4 98 1 L97 3 Q108 4 102 14
        Q95 21 76 60 L88 60 L84 62 Q91 69 70 72
        C63 89 57 106 56 116 L53 114 L53 119 Q38 116 52 76
        L15 87 Q3 118 1 133 L-1 129 L-3 135 Q-15 132 -3 93
        Q-17 100 -20 91 L-18 90 Q-23 85 4 76 L26 26 L10 33 L13 30 Z
        M40 105 Q42 82 66 40 Q45 81 40 105 Z
        M-15 84 L3 75 L-1 76 Z
    """),
    "e": (47, """
        M-8 71 C6 43 37 38 34 55 Q32 72 5 80
        C-2 101 26 87 46 67 Q52 63 49 72 C23 108 -20 112 -9 81
        L-13 78 L-11 77 L-14 74 Z
        M9 71 Q23 64 24 56 Q17 57 9 71 Z
    """),
    "y": (52, """
        M7 48 Q21 42 18 54 L16 54 L17 56 Q-3 93 12 79
        C32 63 38 39 49 46 Q56 48 52 55 L50 55 L36 90 L60 81
        Q65 84 57 89 L31 102 C16 135 -10 165 -26 151
        C-41 136 -3 112 17 99 L25 80 Q5 102 -6 87 Q-15 79 7 48 Z
        M11 112 Q-18 132 -19 144 Q-8 145 11 112 Z
    """),
    ",": (18, "M2 99 Q-4 90 7 83 Q15 79 19 90 Q20 98 0 116 L1 113 Q-10 120 2 99Z"),
    "I": (64, """
        M11 25 Q3 22 10 15 L48 9 L47 7 L57 7 Q68 2 65 11
        Q68 17 51 19 Q31 55 20 92 L32 91 Q40 92 36 100 L34 99
        L32 102 Q7 106 -15 116 Q-24 116 -18 105 L4 96 Q11 65 33 22
        L15 26 L18 24 Z
    """),
    "’": (7, "M-7 47 L8 15 Q15 6 22 17 Q23 21 0 47 L1 44 Q-4 52 -7 47Z"),
    "m": (87, """
        M1 93 Q3 75 17 51 Q30 46 28 57 L25 65
        Q43 41 47 63 L46 70 Q67 39 74 52 L72 53
        C83 55 56 99 73 85 L90 70 Q96 68 93 76
        C73 105 47 103 56 77 L58 68 Q52 73 40 90 Q27 94 33 69
        Q17 85 12 99 Q6 105 1 98 L3 97 Z
    """),
    "B": (77, """
        M1 26 Q-5 17 29 9 L22 9 C90 -8 91 29 48 48
        C90 62 38 100 2 109 Q-16 114 -16 99 L-12 98
        Q-5 63 20 22 L4 29 L7 25 Z
        M20 46 C43 42 91 4 39 17 L40 19 Z
        M26 6 Q55 -3 68 5 L48 3 Z
        M2 95 C30 89 74 54 19 60 L13 63 Z
    """),
    "i": (31, """
        M20 31 C20 20 34 15 35 24 L37 24 Q34 42 21 35 Z
        M9 51 Q24 44 20 58 L18 57 Q-9 109 32 69 Q38 68 34 76
        C7 110 -18 102 9 51 Z
    """),
    "l": (32, """
        M0 70 C9 35 34 -10 44 5 Q54 13 14 72
        C5 108 36 67 39 68 Q46 68 38 78 C15 107 -8 103 0 70 Z
        M18 55 Q35 28 36 17 Q27 28 18 55 Z
    """),
    ".": (20, "M5 90 Q9 78 18 83 Q27 89 16 100 Q3 104 5 90Z"),
}

font = FontBuilder(1280, isTTF=True)
names = {c: f"uni{ord(c):04X}" for c in letters if len(c) == 1}
font.setupGlyphOrder([".notdef", *names.values()])
font.setupCharacterMap({ord(c): name for c, name in names.items()})
glyphs, metrics = {}, {}
for char, (advance, outline) in letters.items():
    name = names.get(char, char)
    pen = TTGlyphPen(None)
    parse_path(outline, TransformPen(Cu2QuPen(pen, 1), (10, 0, 0, -10, 0, 1000)))
    glyph = pen.glyph()
    glyph.recalcBounds(None)
    glyphs[name] = glyph
    metrics[name] = (advance * 10, glyph.xMin)
font.setupGlyf(glyphs)
font.setupHorizontalMetrics(metrics)
font.setupHorizontalHeader(ascent=1000, descent=-280)
font.setupNameTable(dict(familyName="Room Brush", styleName="Regular",
                         psName="RoomBrush-Regular", licenseDescription="All rights reserved"))
font.setupOS2(sTypoAscender=1000, sTypoDescender=-280, usWinAscent=1100, usWinDescent=600)
font.setupPost()
font.font.flavor = "woff2"
font.font.recalcTimestamp = False
font.font["head"].created = font.font["head"].modified = 3850000000
font.save(Path(__file__).resolve().parents[2] / "public/fonts/room-brush.woff2")
