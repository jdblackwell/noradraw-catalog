"""Original NoraDraw catalog line art. CC0-1.0.

Draws on a 240x240 canvas (the same coordinate space as artwork/pages.py in
NoraDraw) and renders 768x768 black-on-white PNGs, matching the built-in
*-line.png pages: stroke 2.2, round caps and joins.
"""
import math
from pathlib import Path

import cairosvg
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SIZE = 768
STROKE = 2.2


def f(v):
    return f"{v:.1f}"


def P(d, fill="white"):
    return f'<path d="{d}" fill="{fill}"/>'


def E(cx, cy, rx, ry, fill="white", rot=None):
    t = f' transform="rotate({rot} {f(cx)} {f(cy)})"' if rot is not None else ""
    return f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}"{t}/>'


def C(cx, cy, r, fill="white"):
    return f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="{fill}"/>'


def R(x, y, w, h, rx=0, fill="white"):
    return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{f(rx)}" fill="{fill}"/>'


def LINE(d):
    """An open detail line (smile, wave crest). No fill."""
    return f'<path d="{d}" fill="none"/>'


def star_points(cx, cy, r, n=5, inner=0.45, rot=-90):
    pts = []
    for i in range(n * 2):
        a = math.radians(rot + i * 180 / n)
        rr = r if i % 2 == 0 else r * inner
        pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr))
    return pts


def STAR(cx, cy, r, fill="white", inner=0.45, rot=-90):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in star_points(cx, cy, r, inner=inner, rot=rot))
    return f'<polygon points="{pts}" fill="{fill}"/>'


def HEART(cx, cy, s, fill="white"):
    d = (f"M{f(cx)} {f(cy + s * 0.9)} "
         f"C{f(cx - s * 1.3)} {f(cy + s * 0.1)} {f(cx - s * 0.9)} {f(cy - s * 0.9)} {f(cx - s * 0.4)} {f(cy - s * 0.9)} "
         f"C{f(cx - s * 0.1)} {f(cy - s * 0.9)} {f(cx)} {f(cy - s * 0.6)} {f(cx)} {f(cy - s * 0.45)} "
         f"C{f(cx)} {f(cy - s * 0.6)} {f(cx + s * 0.1)} {f(cy - s * 0.9)} {f(cx + s * 0.4)} {f(cy - s * 0.9)} "
         f"C{f(cx + s * 0.9)} {f(cy - s * 0.9)} {f(cx + s * 1.3)} {f(cy + s * 0.1)} {f(cx)} {f(cy + s * 0.9)}Z")
    return P(d, fill)


def EYE(cx, cy, r=3.2):
    return C(cx, cy, r, "black") + C(cx + r * 0.35, cy - r * 0.35, r * 0.32, "white")


def CHEEK(cx, cy, rx=4.5, ry=2.8):
    return E(cx, cy, rx, ry)


def DOTS(cx, cy):
    return C(cx - 2.2, cy, 0.9, "black") + C(cx + 2.2, cy, 0.9, "black")


def SPARK(cx, cy, r):
    return STAR(cx, cy, r, inner=0.28, rot=-90)


def cloud(cx, cy, s=1.0):
    # One closed cloud outline built from overlapping bumps, drawn as a single path.
    d = (f"M{f(cx - 22 * s)} {f(cy + 8 * s)} "
         f"C{f(cx - 30 * s)} {f(cy + 8 * s)} {f(cx - 31 * s)} {f(cy - 3 * s)} {f(cx - 22 * s)} {f(cy - 5 * s)} "
         f"C{f(cx - 22 * s)} {f(cy - 15 * s)} {f(cx - 8 * s)} {f(cy - 18 * s)} {f(cx - 3 * s)} {f(cy - 10 * s)} "
         f"C{f(cx + 2 * s)} {f(cy - 19 * s)} {f(cx + 17 * s)} {f(cy - 16 * s)} {f(cx + 16 * s)} {f(cy - 6 * s)} "
         f"C{f(cx + 27 * s)} {f(cy - 6 * s)} {f(cx + 28 * s)} {f(cy + 8 * s)} {f(cx + 19 * s)} {f(cy + 8 * s)} Z")
    return P(d)


def rocket():
    a = []
    # stars and planet behind
    a.append(STAR(40, 46, 11))
    a.append(STAR(200, 40, 8))
    a.append(STAR(206, 150, 9))
    a.append(STAR(36, 160, 7))
    a.append(SPARK(70, 24, 6))
    a.append(C(196, 92, 15))
    a.append(E(196, 92, 24, 6, rot=-20))
    a.append(cloud(58, 196, 0.9))
    a.append(cloud(182, 206, 0.75))
    # flame (behind body)
    a.append(P("M104 168 Q100 196 120 222 Q140 196 136 168Z"))
    a.append(P("M111 172 Q109 190 120 204 Q131 190 129 172Z"))
    # fins
    a.append(P("M96 118 Q70 132 66 172 Q84 166 98 156Z"))
    a.append(P("M144 118 Q170 132 174 172 Q156 166 142 156Z"))
    # body
    a.append(P("M120 18 Q156 52 152 120 Q150 156 142 172 L98 172 Q90 156 88 120 Q84 52 120 18Z"))
    # nose band
    a.append(P("M101 50 Q120 40 139 50 Q136 60 134 66 Q120 60 106 66 Q104 60 101 50Z"))
    # window
    a.append(C(120, 98, 20))
    a.append(C(120, 98, 13))
    # smile in window
    a.append(EYE(115, 95, 2.2))
    a.append(EYE(125, 95, 2.2))
    a.append(LINE("M115 101 Q120 106 125 101"))
    # bottom band
    a.append(R(96, 158, 48, 14, 3))
    return "".join(a)


def brontosaurus():
    a = []
    # sun and clouds
    a.append(C(200, 42, 16))
    for i in range(8):
        ang = math.radians(i * 45)
        x1, y1 = 200 + math.cos(ang) * 21, 42 + math.sin(ang) * 21
        x2, y2 = 200 + math.cos(ang) * 28, 42 + math.sin(ang) * 28
        a.append(f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}"/>')
    a.append(cloud(52, 40, 0.8))
    # ground
    a.append(P("M0 196 Q60 184 120 196 Q180 208 240 194 V240 H0Z"))
    # tail
    a.append(P("M150 140 Q196 146 226 118 Q214 150 186 164 Q166 172 146 164Z"))
    # legs
    a.append(R(92, 160, 20, 42, 8))
    a.append(R(140, 160, 20, 42, 8))
    a.append(R(112, 166, 18, 38, 8))
    # body
    a.append(E(126, 146, 52, 34))
    # neck + head as one outline
    a.append(P("M84 140 Q70 110 74 78 Q76 52 96 46 Q116 42 122 58 Q126 72 112 78 Q100 82 98 96 Q96 118 108 136Z"))
    # belly
    a.append(E(126, 156, 32, 18))
    # spots
    a.append(C(140, 132, 7))
    a.append(C(158, 146, 5))
    # face
    a.append(EYE(104, 60, 3.4))
    a.append(C(88, 66, 1.4, "black"))
    a.append(LINE("M86 72 Q94 78 104 72"))
    a.append(CHEEK(112, 70, 4, 2.5))
    # toes
    a.append(LINE("M98 194 V202 M106 194 V202"))
    a.append(LINE("M146 194 V202 M154 194 V202"))
    # plants
    a.append(P("M30 200 Q22 176 34 160 Q40 180 36 200Z"))
    a.append(P("M36 200 Q44 178 58 172 Q52 190 42 200Z"))
    a.append(P("M204 202 Q200 184 210 172 Q216 188 210 202Z"))
    a.append(C(186, 206, 6))
    a.append(C(186, 206, 2.2))
    return "".join(a)


def octopus():
    a = []
    # bubbles
    a.append(C(40, 44, 9))
    a.append(C(58, 28, 5))
    a.append(C(200, 40, 7))
    a.append(C(212, 62, 4))
    a.append(STAR(30, 110, 8))
    a.append(STAR(210, 120, 8))
    # seabed
    a.append(P("M0 206 Q60 196 120 206 Q180 216 240 204 V240 H0Z"))
    # seaweed
    a.append(P("M22 214 Q10 190 24 170 Q30 186 26 196 Q36 180 34 166 Q44 188 32 214Z"))
    a.append(P("M214 214 Q226 192 214 172 Q206 190 212 198 Q202 184 204 170 Q194 192 206 214Z"))
    # tentacles behind head: 6 curls
    tent = [
        "M70 128 Q40 140 34 164 Q30 184 48 184 Q60 184 56 172 Q54 166 60 164",
        "M84 140 Q66 166 70 186 Q74 202 88 196 Q98 190 90 182",
        "M104 146 Q98 176 108 194 Q116 206 126 196",
        "M136 146 Q142 176 132 194 Q124 206 114 196",
        "M156 140 Q174 166 170 186 Q166 202 152 196 Q142 190 150 182",
        "M170 128 Q200 140 206 164 Q210 184 192 184 Q180 184 184 172 Q186 166 180 164",
    ]
    # Draw tentacles as thick outlined strokes: stroke outline via two passes is hard,
    # so each tentacle is a closed ribbon path.
    ribbons = [
        # left outer
        "M66 122 Q34 132 28 160 Q24 188 48 190 Q66 190 62 174 Q60 166 52 168 Q44 170 46 162 Q50 146 74 140Z",
        # left inner
        "M82 136 Q60 160 64 184 Q68 206 88 202 Q104 198 96 184 Q92 176 86 182 Q80 186 80 178 Q80 162 96 148Z",
        # middle left
        "M102 144 Q92 170 100 190 Q106 208 122 202 Q134 196 126 186 Q120 180 116 186 Q112 190 112 182 Q110 166 118 150Z",
        # middle right
        "M138 144 Q148 170 140 190 Q134 208 118 202 Q106 196 114 186 Q120 180 124 186 Q128 190 128 182 Q130 166 122 150Z",
        # right inner
        "M158 136 Q180 160 176 184 Q172 206 152 202 Q136 198 144 184 Q148 176 154 182 Q160 186 160 178 Q160 162 144 148Z",
        # right outer
        "M174 122 Q206 132 212 160 Q216 188 192 190 Q174 190 178 174 Q180 166 188 168 Q196 170 194 162 Q190 146 166 140Z",
    ]
    for r in ribbons:
        a.append(P(r))
    # head
    a.append(P("M120 34 Q172 34 176 92 Q178 128 150 140 Q120 150 90 140 Q62 128 64 92 Q68 34 120 34Z"))
    # face
    a.append(EYE(102, 92, 5))
    a.append(EYE(138, 92, 5))
    a.append(LINE("M108 108 Q120 120 132 108"))
    a.append(CHEEK(90, 106, 6, 3.5))
    a.append(CHEEK(150, 106, 6, 3.5))
    # suction cups
    for cx, cy in ((44, 160), (50, 176), (78, 176), (84, 190), (196, 160), (190, 176), (162, 176), (156, 190)):
        a.append(C(cx, cy, 3))
    # shell / bow on head
    a.append(P("M112 44 Q100 34 102 48 Q104 56 114 50Z"))
    a.append(P("M128 44 Q140 34 138 48 Q136 56 126 50Z"))
    a.append(C(120, 47, 4))
    return "".join(a)


def mushroom_house():
    a = []
    a.append(C(204, 40, 14))
    a.append(cloud(46, 42, 0.8))
    a.append(STAR(150, 30, 7))
    # ground
    a.append(P("M0 200 Q60 190 120 200 Q180 210 240 198 V240 H0Z"))
    # stem / house
    a.append(P("M78 112 Q72 160 70 200 Q120 210 170 200 Q168 160 162 112Z"))
    # cap
    a.append(P("M22 118 Q26 40 120 34 Q214 40 218 118 Q170 132 120 130 Q70 132 22 118Z"))
    # cap spots
    a.append(E(70, 84, 14, 11, rot=-15))
    a.append(E(120, 62, 16, 12))
    a.append(E(172, 86, 13, 10, rot=15))
    a.append(E(44, 108, 8, 6))
    a.append(E(196, 110, 8, 6))
    # door
    a.append(P("M104 200 V168 Q120 150 136 168 V200 Q120 204 104 200Z"))
    a.append(C(130, 184, 2.2, "black"))
    # windows
    a.append(C(88, 150, 9))
    a.append(LINE("M88 141 V159 M79 150 H97"))
    a.append(C(152, 150, 9))
    a.append(LINE("M152 141 V159 M143 150 H159"))
    # path
    a.append(P("M108 204 Q104 222 96 240 H146 Q136 222 132 204Z"))
    # flowers
    for cx, cy in ((40, 206), (58, 214), (196, 208), (180, 218)):
        a.append(C(cx, cy, 6))
        a.append(C(cx, cy, 2.2))
        a.append(LINE(f"M{cx} {cy + 6} V{cy + 16}"))
    # small mushroom
    a.append(R(206, 196, 8, 16, 3))
    a.append(P("M198 198 Q200 184 210 184 Q220 184 222 198 Q210 202 198 198Z"))
    return "".join(a)


def butterfly():
    a = []
    # flowers background
    a.append(cloud(44, 36, 0.7))
    a.append(STAR(206, 40, 9))
    a.append(SPARK(30, 120, 6))
    a.append(SPARK(212, 130, 6))
    # upper wings
    a.append(P("M112 104 Q80 40 40 52 Q16 62 30 100 Q42 130 112 124Z"))
    a.append(P("M128 104 Q160 40 200 52 Q224 62 210 100 Q198 130 128 124Z"))
    # lower wings
    a.append(P("M112 124 Q60 124 48 156 Q40 190 72 196 Q104 200 114 160Z"))
    a.append(P("M128 124 Q180 124 192 156 Q200 190 168 196 Q136 200 126 160Z"))
    # wing patterns
    a.append(C(62, 86, 14))
    a.append(C(62, 86, 7))
    a.append(C(178, 86, 14))
    a.append(C(178, 86, 7))
    a.append(HEART(80, 160, 12))
    a.append(HEART(160, 160, 12))
    a.append(C(44, 108, 5))
    a.append(C(196, 108, 5))
    # body
    a.append(E(120, 130, 11, 52))
    a.append(C(120, 74, 14))
    # stripes on body
    a.append(LINE("M110 124 Q120 128 130 124"))
    a.append(LINE("M110 142 Q120 146 130 142"))
    a.append(LINE("M112 158 Q120 162 128 158"))
    # face
    a.append(EYE(114, 72, 2.8))
    a.append(EYE(126, 72, 2.8))
    a.append(LINE("M115 79 Q120 84 125 79"))
    a.append(CHEEK(108, 78, 3.5, 2.2))
    a.append(CHEEK(132, 78, 3.5, 2.2))
    # antennae with round tips
    a.append(LINE("M114 62 Q104 44 94 40"))
    a.append(LINE("M126 62 Q136 44 146 40"))
    a.append(C(92, 38, 4))
    a.append(C(148, 38, 4))
    # ground flowers
    a.append(P("M0 214 Q60 206 120 214 Q180 222 240 212 V240 H0Z"))
    for cx in (36, 120, 204):
        a.append(LINE(f"M{cx} 236 V214"))
        for k in range(5):
            ang = math.radians(-90 + k * 72)
            a.append(E(cx + math.cos(ang) * 6, 210 + math.sin(ang) * 6, 4, 4))
        a.append(C(cx, 210, 2.5))
    return "".join(a)


def sailboat():
    a = []
    a.append(C(48, 44, 18))
    for i in range(8):
        ang = math.radians(i * 45 + 22)
        x1, y1 = 48 + math.cos(ang) * 23, 44 + math.sin(ang) * 23
        x2, y2 = 48 + math.cos(ang) * 30, 44 + math.sin(ang) * 30
        a.append(f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}"/>')
    a.append(cloud(170, 40, 0.9))
    # gulls
    a.append(LINE("M110 70 Q116 64 122 70 Q128 64 134 70"))
    a.append(LINE("M196 84 Q201 79 206 84 Q211 79 216 84"))
    # sails behind mast
    a.append(P("M116 40 L116 150 L52 150 Q70 100 116 40Z"))
    a.append(P("M124 52 L124 150 L190 150 Q170 104 124 52Z"))
    # sail stripes
    a.append(LINE("M116 78 Q92 84 74 96"))
    a.append(LINE("M124 92 Q150 100 166 112"))
    # mast
    a.append(R(116, 30, 8, 124, 2))
    # flag
    a.append(P("M124 30 L150 38 L124 46Z"))
    # hull
    a.append(P("M36 154 H204 L186 182 Q120 196 54 182Z"))
    a.append(LINE("M44 166 Q120 176 196 166"))
    a.append(C(120, 170, 5))
    # waves: three bands
    a.append(P("M0 184 Q20 174 40 184 Q60 194 80 184 Q100 174 120 184 Q140 194 160 184 Q180 174 200 184 Q220 194 240 184 V206 Q220 216 200 206 Q180 196 160 206 Q140 216 120 206 Q100 196 80 206 Q60 216 40 206 Q20 196 0 206Z"))
    a.append(P("M0 206 Q20 196 40 206 Q60 216 80 206 Q100 196 120 206 Q140 216 160 206 Q180 196 200 206 Q220 216 240 206 V226 Q220 236 200 226 Q180 216 160 226 Q140 236 120 226 Q100 216 80 226 Q60 236 40 226 Q20 216 0 226Z"))
    a.append(P("M0 226 Q20 216 40 226 Q60 236 80 226 Q100 216 120 226 Q140 236 160 226 Q180 216 200 226 Q220 236 240 226 V240 H0Z"))
    # fish
    a.append(P("M150 214 Q160 206 172 214 Q160 222 150 214Z"))
    a.append(P("M150 214 L142 208 L144 214 L142 220Z"))
    a.append(C(166, 213, 1.2, "black"))
    return "".join(a)


def unicorn():
    a = []
    # sky
    a.append(STAR(206, 40, 10))
    a.append(STAR(150, 26, 6))
    a.append(SPARK(222, 78, 6))
    a.append(cloud(196, 112, 0.62))
    # rainbow: three closed bands rising from the left edge
    def band(r_out, r_in):
        cx, cy = 8, 196
        return P(f"M{f(cx)} {f(cy - r_out)} A{f(r_out)} {f(r_out)} 0 0 1 {f(cx + r_out)} {f(cy)} "
                 f"L{f(cx + r_in)} {f(cy)} A{f(r_in)} {f(r_in)} 0 0 0 {f(cx)} {f(cy - r_in)} Z")
    a.append(band(92, 80))
    a.append(band(80, 68))
    a.append(band(68, 56))
    # ground
    a.append(P("M0 206 Q60 198 120 206 Q180 214 240 204 V240 H0Z"))
    # tail behind body
    a.append(P("M160 128 Q186 112 204 126 Q196 132 200 142 Q208 150 198 160 Q202 172 188 178 Q192 164 180 158 Q170 154 160 146Z"))
    # legs
    a.append(R(92, 166, 15, 42, 7))
    a.append(R(146, 166, 15, 42, 7))
    a.append(R(110, 172, 14, 38, 6))
    a.append(R(130, 172, 14, 38, 6))
    # hooves
    a.append(LINE("M92 198 H107 M146 198 H161"))
    # body
    a.append(E(126, 150, 46, 31))
    # neck
    a.append(P("M92 140 Q84 112 92 90 L118 84 Q112 112 122 132 Q108 140 92 140Z"))
    # mane along back of neck
    a.append(P("M92 90 Q76 84 80 70 Q68 66 76 54 Q66 44 80 40 Q84 30 96 36 Q92 48 100 52 Q92 62 100 70 Q92 80 100 88 Q96 92 92 90Z"))
    # head
    a.append(P("M92 62 Q96 44 118 44 Q140 44 146 58 L160 66 Q168 72 160 80 Q150 86 138 82 Q124 92 108 86 Q92 82 92 62Z"))
    # ear
    a.append(P("M124 46 Q126 30 136 32 Q140 40 134 48Z"))
    # horn
    a.append(P("M106 46 L112 12 L122 44Z"))
    a.append(LINE("M108 38 L119 34 M110 28 L116 26"))
    # forelock
    a.append(P("M100 46 Q96 34 106 32 Q104 40 110 44Z"))
    # face
    a.append(EYE(124, 62, 3.6))
    a.append(C(156, 72, 1.6, "black"))
    a.append(LINE("M146 78 Q152 82 158 77"))
    a.append(CHEEK(136, 74, 4.2, 2.6))
    # hearts and flowers
    a.append(HEART(206, 160, 8))
    a.append(HEART(36, 176, 7))
    a.append(C(62, 216, 6))
    a.append(C(62, 216, 2.2))
    a.append(C(190, 218, 6))
    a.append(C(190, 218, 2.2))
    return "".join(a)


def castle():
    a = []
    # moon and stars
    pts = []
    for i in range(25):
        ang = math.radians(100 + i * (340 - 100) / 24)
        pts.append((40 + math.cos(ang) * 20, 42 + math.sin(ang) * 20))
    for i in range(25):
        ang = math.radians(340 - i * (340 - 100) / 24)
        pts.append((47 + math.cos(ang) * 15, 42 + math.sin(ang) * 15))
    a.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + '" fill="white"/>')
    a.append(STAR(190, 36, 11))
    a.append(STAR(150, 24, 6))
    a.append(STAR(214, 80, 7))
    a.append(STAR(24, 96, 7))
    a.append(SPARK(120, 30, 6))
    # ground
    a.append(P("M0 206 Q60 198 120 206 Q180 214 240 204 V240 H0Z"))
    # side towers
    a.append(R(40, 110, 36, 98))
    a.append(R(164, 110, 36, 98))
    # tower roofs
    a.append(P("M34 112 L58 70 L82 112Z"))
    a.append(P("M158 112 L182 70 L206 112Z"))
    # flags
    a.append(LINE("M58 70 V54"))
    a.append(P("M58 54 L76 60 L58 66Z"))
    a.append(LINE("M182 70 V54"))
    a.append(P("M182 54 L200 60 L182 66Z"))
    # center block
    a.append(R(76, 120, 88, 88))
    # battlements
    a.append(P("M76 120 V104 H88 V112 H98 V104 H110 V112 H130 V104 H142 V112 H152 V104 H164 V120Z"))
    # center tower
    a.append(R(100, 78, 40, 30))
    a.append(P("M94 80 L120 46 L146 80Z"))
    a.append(LINE("M120 46 V32"))
    a.append(P("M120 32 L138 38 L120 44Z"))
    # windows
    a.append(P("M50 150 V136 Q58 126 66 136 V150Z"))
    a.append(P("M174 150 V136 Q182 126 190 136 V150Z"))
    a.append(P("M112 100 V92 Q120 84 128 92 V100Z"))
    a.append(C(120, 140, 10))
    a.append(LINE("M120 130 V150 M110 140 H130"))
    # door
    a.append(P("M104 208 V176 Q120 156 136 176 V208Z"))
    a.append(LINE("M120 164 V208"))
    a.append(C(115, 192, 1.8, "black"))
    a.append(C(125, 192, 1.8, "black"))
    # bricks
    a.append(LINE("M40 170 H76 M164 170 H200 M76 160 H104 M136 160 H164"))
    # path
    a.append(P("M106 208 Q100 226 92 240 H148 Q140 226 134 208Z"))
    # bushes
    a.append(E(26, 204, 14, 10))
    a.append(E(214, 204, 14, 10))
    return "".join(a)


PAGES = [
    dict(id="rocket-in-space", title="Rocket in Space", theme="space", level=1, draw=rocket),
    dict(id="happy-brontosaurus", title="Happy Brontosaurus", theme="animals", level=0, draw=brontosaurus),
    dict(id="friendly-octopus", title="Friendly Octopus", theme="ocean", level=1, draw=octopus),
    dict(id="cozy-mushroom-house", title="Cozy Mushroom House", theme="fantasy", level=1, draw=mushroom_house),
    dict(id="smiling-butterfly", title="Smiling Butterfly", theme="animals", level=0, draw=butterfly),
    dict(id="sailboat-on-waves", title="Sailboat on Waves", theme="ocean", level=1, draw=sailboat),
    dict(id="baby-unicorn", title="Baby Unicorn", theme="fantasy", level=2, draw=unicorn),
    dict(id="starry-castle", title="Starry Castle", theme="fantasy", level=2, draw=castle),
]



def close_pinholes(im: Image.Image, limit: int = 12) -> Image.Image:
    """Turn enclosed white specks smaller than `limit` pixels into ink.

    Sharp joins can leave 1-5 pixel white pockets that are too small to color
    and look like broken gaps. Real details (star centers, eye highlights) are larger.
    """
    from collections import deque
    w, h = im.size
    px = im.load()
    seen = bytearray(w * h)
    for y in range(h):
        for x in range(w):
            i = y * w + x
            if seen[i] or px[x, y][0] < 185:
                continue
            q = deque([(x, y)])
            seen[i] = 1
            cells = []
            border = False
            while q:
                cx, cy = q.popleft()
                cells.append((cx, cy))
                if cx in (0, w - 1) or cy in (0, h - 1):
                    border = True
                for nx, ny in ((cx - 1, cy), (cx + 1, cy), (cx, cy - 1), (cx, cy + 1)):
                    if 0 <= nx < w and 0 <= ny < h and not seen[ny * w + nx] and px[nx, ny][0] >= 185:
                        seen[ny * w + nx] = 1
                        q.append((nx, ny))
            if not border and len(cells) < limit:
                for cx, cy in cells:
                    px[cx, cy] = (0, 0, 0)
    return im


def svg_for(draw):
    art = draw()
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 240">'
            f'<rect width="240" height="240" fill="white"/>'
            f'<g stroke="black" stroke-linejoin="round" stroke-linecap="round" stroke-width="{STROKE}">{art}</g></svg>')


def render(draw, dest: Path):
    raw = dest.with_suffix(".raw.png")
    cairosvg.svg2png(bytestring=svg_for(draw).encode(), write_to=str(raw), output_width=SIZE, output_height=SIZE)
    im = Image.open(raw).convert("L")
    # Snap anti-aliased edges to pure black / pure white. Midpoint keeps the stroke weight.
    bw = im.point(lambda v: 0 if v < 160 else 255).convert("RGB")
    bw = close_pinholes(bw)
    bw.save(dest, optimize=True)
    raw.unlink()


if __name__ == "__main__":
    out = ROOT / "pages"
    out.mkdir(exist_ok=True)
    for page in PAGES:
        render(page["draw"], out / f"{page['id']}.png")
        print("drew", page["id"])
