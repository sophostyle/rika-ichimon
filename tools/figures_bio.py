"""単元1（いろいろな生物とその共通点）の図。教科書の図は写さず、ここで新しく描く。"""
from figures import svg, line, text, INK, SOFT

LEAF = "#5E9B4E"
LEAF_SOFT = "#CFE5C3"
PETAL = "#F6D3DD"
YELLOW = "#F2C94C"
BOX = "#EAF3F6"


def lbl(x, y, s, size=14):
    return text(x, y + 5, s, size, INK, "middle", "700")


def leader(x1, y1, x2, y2):
    return line(x1, y1, x2, y2, SOFT, 1.2)


def mirror_x(path_pts, cx):
    return [(2 * cx - x, y) for x, y in path_pts]


# ---------------------------------------------------------------- 花のつくり
def fig_flower():
    b = ""
    petal = "M150,168 C120,165 58,132 62,96 C66,78 98,86 112,102 C132,124 145,150 150,168 Z"
    petal_r = "M170,168 C200,165 262,132 258,96 C254,78 222,86 208,102 C188,124 175,150 170,168 Z"
    b += f'<path d="{petal}" fill="{PETAL}" stroke="{INK}" stroke-width="1.5"/>'
    b += f'<path d="{petal_r}" fill="{PETAL}" stroke="{INK}" stroke-width="1.5"/>'
    sep = "M152,174 C135,178 110,174 98,162 C114,158 136,163 152,171 Z"
    sep_r = "M168,174 C185,178 210,174 222,162 C206,158 184,163 168,171 Z"
    b += f'<path d="{sep}" fill="{LEAF_SOFT}" stroke="{LEAF}" stroke-width="1.5"/>'
    b += f'<path d="{sep_r}" fill="{LEAF_SOFT}" stroke="{LEAF}" stroke-width="1.5"/>'
    b += line(160, 172, 160, 215, LEAF, 6)
    # おしべ
    b += line(141, 166, 128, 82, INK, 1.8) + f'<ellipse cx="128" cy="74" rx="6" ry="9" fill="{YELLOW}" stroke="{INK}" stroke-width="1.5"/>'
    b += line(179, 166, 192, 82, INK, 1.8) + f'<ellipse cx="192" cy="74" rx="6" ry="9" fill="{YELLOW}" stroke="{INK}" stroke-width="1.5"/>'
    # めしべ
    b += f'<ellipse cx="160" cy="142" rx="16" ry="25" fill="#DDEFD3" stroke="{INK}" stroke-width="1.8"/>'
    b += line(160, 117, 160, 62, INK, 2.5)
    b += f'<ellipse cx="160" cy="57" rx="9" ry="5" fill="#E9A23B" stroke="{INK}" stroke-width="1.5"/>'
    for y in (130, 142, 154):
        b += f'<circle cx="160" cy="{y}" r="4.5" fill="#FFF3C4" stroke="{INK}" stroke-width="1.2"/>'
    # 記号
    b += leader(169, 55, 232, 44) + lbl(242, 44, "ア")
    b += leader(198, 74, 242, 82) + lbl(252, 82, "イ")
    b += leader(176, 150, 242, 150) + lbl(252, 150, "ウ")
    b += leader(156, 142, 46, 142) + lbl(36, 142, "エ")
    b += leader(82, 104, 46, 88) + lbl(36, 86, "オ")
    b += leader(210, 168, 242, 186) + lbl(252, 188, "カ")
    return svg(b, 300, 222, label="花のつくりの模式図。アからカの記号がついている")


# ---------------------------------------------------------------- 葉脈と根
def _net_leaf(cx, top, bot):
    mid = (top + bot) / 2
    o = (f'<path d="M{cx},{top} C{cx+30},{top+20} {cx+30},{bot-25} {cx},{bot} '
         f'C{cx-30},{bot-25} {cx-30},{top+20} {cx},{top} Z" fill="{LEAF_SOFT}" stroke="{LEAF}" stroke-width="1.8"/>')
    o += line(cx, top + 4, cx, bot + 14, LEAF, 2.2)
    for i, y in enumerate(range(int(top) + 18, int(bot) - 8, 14)):
        w = 20 if abs(y - mid) < 25 else 13
        o += line(cx, y + 6, cx + w, y - 4, LEAF, 1.3) + line(cx, y + 6, cx - w, y - 4, LEAF, 1.3)
        o += line(cx + w * 0.55, y + 0.5, cx + w * 0.75, y + 9, LEAF, 0.9)
        o += line(cx - w * 0.55, y + 0.5, cx - w * 0.75, y + 9, LEAF, 0.9)
    return o


def _par_leaf(cx, top, bot):
    o = (f'<path d="M{cx},{top} C{cx+16},{top+30} {cx+16},{bot-10} {cx+9},{bot} L{cx-9},{bot} '
         f'C{cx-16},{bot-10} {cx-16},{top+30} {cx},{top} Z" fill="{LEAF_SOFT}" stroke="{LEAF}" stroke-width="1.8"/>')
    for dx in (-8, -4, 0, 4, 8):
        o += f'<path d="M{cx},{top+6} Q{cx+dx*1.6},{(top+bot)/2} {cx+dx},{bot}" fill="none" stroke="{LEAF}" stroke-width="1"/>'
    return o


def _tap_root(cx, top):
    o = f'<path d="M{cx-4},{top} L{cx+4},{top} L{cx+1},{top+95} L{cx-1},{top+95} Z" fill="#B8865B"/>'
    for i, y in enumerate(range(top + 14, top + 90, 12)):
        s = -1 if i % 2 else 1
        L = 26 - i * 2
        o += line(cx, y, cx + s * L, y + 14, "#B8865B", 1.3)
        o += line(cx, y + 5, cx - s * (L - 8), y + 16, "#B8865B", 1.1)
    return o


def _fibrous_root(cx, top):
    o = ""
    for dx in (-30, -22, -14, -7, 0, 7, 14, 22, 30):
        o += f'<path d="M{cx},{top} Q{cx+dx*0.5},{top+40} {cx+dx},{top+90}" fill="none" stroke="#B8865B" stroke-width="1.6"/>'
    return o


def fig_leaf_root():
    b = ""
    b += _net_leaf(42, 20, 120) + lbl(42, 160, "ア")
    b += _par_leaf(122, 18, 132) + lbl(122, 160, "イ")
    b += line(178, 30, 306, 30, "#8A6A4A", 2) + line(178, 30, 306, 30, "#8A6A4A", 1)
    b += f'<rect x="178" y="30" width="128" height="104" fill="#F5EEE6"/>'
    b += line(178, 30, 306, 30, "#8A6A4A", 2)
    b += line(208, 14, 208, 30, LEAF, 3) + _tap_root(208, 30) + lbl(208, 160, "ウ")
    b += line(276, 14, 276, 30, LEAF, 3) + _fibrous_root(276, 30) + lbl(276, 160, "エ")
    b += text(82, 186, "葉のすじ", 11, SOFT) + text(242, 186, "根", 11, SOFT)
    return svg(b, 320, 196, label="ア、イは葉のすじのようす、ウ、エは根のようす")


# ---------------------------------------------------------------- 分類の図（共通）
def _box(x, y, w, h, s, size=11, fill=BOX, bold=False):
    o = f'<rect x="{x}" y="{y-h/2}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{SOFT}" stroke-width="1.2"/>'
    o += text(x + w / 2, y + size * 0.36, s, size, INK, "middle", "700" if bold else "600")
    return o


def _letter(x, y, s):
    o = f'<rect x="{x}" y="{y-13}" width="30" height="26" rx="5" fill="#fff" stroke="{INK}" stroke-width="1.8"/>'
    return o + text(x + 15, y + 5, s, 14, INK, "middle", "700")


def _branch(x1, y1, x2, ys):
    """x1,y1 から縦線を引き、各 y へ x2 まで横線をのばす。"""
    o = line(x1, y1, x1 + 8, y1, SOFT, 1.4)
    xm = x1 + 8
    o += line(xm, min(ys), xm, max(ys), SOFT, 1.4)
    for y in ys:
        o += line(xm, y, x2, y, SOFT, 1.4)
    return o


def fig_plant_tree():
    b = ""
    b += _box(4, 110, 40, 26, "植物", 12, "#fff", True)
    b += _branch(44, 110, 60, [60, 170])
    b += _box(60, 60, 72, 24, "種子でふえる")
    b += _box(60, 170, 72, 24, "胞子でふえる")
    b += _branch(132, 60, 146, [32, 96])
    b += _box(146, 32, 70, 22, "子房がある")
    b += _box(146, 96, 70, 22, "子房がない")
    b += _branch(216, 32, 230, [16, 48])
    b += _box(230, 16, 58, 22, "子葉2枚", 10) + _letter(298, 16, "A")
    b += _box(230, 48, 58, 22, "子葉1枚", 10) + _letter(298, 48, "B")
    b += line(216, 96, 298, 96, SOFT, 1.4) + _letter(298, 96, "C")
    b += _branch(132, 170, 146, [146, 194])
    b += _box(146, 146, 142, 22, "葉・茎・根の区別がある", 10) + _letter(298, 146, "D")
    b += _box(146, 194, 142, 22, "葉・茎・根の区別がない", 10) + _letter(298, 194, "E")
    return svg(b, 332, 210, label="植物を特徴で分類した図。AからEのグループがある")


def fig_animal_tree():
    b = ""
    b += _box(2, 120, 40, 26, "動物", 12, "#fff", True)
    b += _branch(42, 120, 54, [80, 232])
    b += _box(54, 80, 60, 24, "背骨あり")
    b += _box(54, 232, 60, 24, "背骨なし")
    b += _branch(114, 80, 126, [18, 110])
    b += _box(126, 18, 44, 22, "胎生")
    b += line(170, 18, 322, 18, SOFT, 1.4) + _letter(322, 18, "A")
    b += _box(126, 110, 44, 22, "卵生")
    b += _branch(170, 110, 182, [70, 150])
    b += _box(182, 70, 72, 22, "殻のある卵", 10)
    b += _box(182, 150, 72, 22, "殻のない卵", 10)
    b += _branch(254, 70, 264, [52, 88])
    b += _box(264, 52, 50, 20, "羽毛", 10) + _letter(322, 52, "B")
    b += _box(264, 88, 50, 20, "うろこ", 10) + _letter(322, 88, "C")
    b += _branch(254, 150, 264, [132, 168])
    b += _box(264, 132, 50, 20, "一生えら", 9) + _letter(322, 132, "D")
    b += _box(264, 168, 50, 20, "成体は肺", 9) + _letter(322, 168, "E")
    b += _branch(114, 232, 126, [212, 252])
    b += _box(126, 212, 128, 22, "外骨格・からだに節", 10)
    b += line(254, 212, 322, 212, SOFT, 1.4) + _letter(322, 212, "F")
    b += _box(126, 252, 128, 22, "外とう膜・節がない", 10)
    b += line(254, 252, 322, 252, SOFT, 1.4) + _letter(322, 252, "G")
    return svg(b, 356, 268, label="動物を特徴で分類した図。AからGのグループがある")


# ---------------------------------------------------------------- 恒温・変温
def fig_body_temp():
    x0, y0, W, H = 52, 170, 240, 150   # 0〜40℃ を 240px / 150px
    sx, sy = W / 40, H / 40
    b = ""
    for v in range(0, 41, 10):
        b += line(x0 + v * sx, y0, x0 + v * sx, y0 - H, "#E3E9EB", 1)
        b += line(x0, y0 - v * sy, x0 + W, y0 - v * sy, "#E3E9EB", 1)
        b += text(x0 + v * sx, y0 + 16, str(v), 11, SOFT)
        b += text(x0 - 8, y0 - v * sy + 4, str(v), 11, SOFT, "end")
    b += line(x0, y0, x0 + W, y0, INK, 1.5) + line(x0, y0, x0, y0 - H, INK, 1.5)
    b += text(x0 + W / 2, y0 + 34, "まわりの温度〔℃〕", 11, SOFT)
    b += text(x0 - 30, y0 - H - 10, "体温〔℃〕", 11, SOFT, "start")
    b += line(x0 + 5 * sx, y0 - 37 * sy, x0 + 35 * sx, y0 - 37.5 * sy, "#D2553F", 3)
    b += text(x0 + 35 * sx + 8, y0 - 37.5 * sy + 5, "X", 14, "#D2553F", "start", "700")
    b += line(x0 + 5 * sx, y0 - 6 * sy, x0 + 35 * sx, y0 - 35 * sy, "#2F7FB5", 3)
    b += text(x0 + 35 * sx + 8, y0 - 33 * sy + 10, "Y", 14, "#2F7FB5", "start", "700")
    return svg(b, 320, 212, label="まわりの温度と体温の関係を表すグラフ。XとYの2種類の動物")


# ---------------------------------------------------------------- 昆虫のからだ
def fig_insect():
    b = ""
    cx = 160
    b += f'<ellipse cx="{cx}" cy="50" rx="17" ry="15" fill="#D9CBB0" stroke="{INK}" stroke-width="1.8"/>'
    b += f'<path d="M{cx-6},37 Q{cx-20},14 {cx-34},10" fill="none" stroke="{INK}" stroke-width="1.5"/>'
    b += f'<path d="M{cx+6},37 Q{cx+20},14 {cx+34},10" fill="none" stroke="{INK}" stroke-width="1.5"/>'
    b += f'<ellipse cx="{cx}" cy="92" rx="22" ry="24" fill="#C9B793" stroke="{INK}" stroke-width="1.8"/>'
    b += f'<ellipse cx="{cx}" cy="160" rx="27" ry="42" fill="#D9CBB0" stroke="{INK}" stroke-width="1.8"/>'
    for y in (138, 152, 166, 180):
        b += f'<path d="M{cx-25},{y} Q{cx},{y+6} {cx+25},{y}" fill="none" stroke="{SOFT}" stroke-width="1"/>'
    for (y, dy) in ((78, -22), (92, 0), (106, 24)):
        for s in (1, -1):
            b += f'<path d="M{cx+s*20},{y} L{cx+s*52},{y+dy*0.4-6} L{cx+s*66},{y+dy+14}" fill="none" stroke="{INK}" stroke-width="2"/>'
    for y in (140, 160, 180):
        b += f'<circle cx="{cx-22}" cy="{y}" r="2.2" fill="{INK}"/>'
    b += leader(cx + 17, 50, 236, 46) + lbl(248, 46, "ア")
    b += leader(cx + 22, 96, 236, 96) + lbl(248, 96, "イ")
    b += leader(cx + 27, 160, 236, 160) + lbl(248, 160, "ウ")
    b += leader(cx - 22, 160, 84, 178) + text(78, 182, "・は小さな穴", 10, SOFT, "end")
    return svg(b, 300, 212, label="昆虫の成虫のからだの模式図。アからウの部分に分かれている")


# ---------------------------------------------------------------- マツの枝
def _cone(x, y, w, h, fill, stroke):
    o = f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/>'
    for i in range(-2, 3):
        o += line(x - w * 0.8, y + i * h * 0.3, x + w * 0.8, y + i * h * 0.3 - 2, stroke, 0.8)
    return o


def fig_pine():
    b = ""
    b += line(150, 205, 150, 30, "#8A6A4A", 6)
    for y in (60, 110, 160):
        for s in (1, -1):
            for k in range(5):
                b += line(150, y + k * 3, 150 + s * (40 + k * 6), y - 20 + k * 6, LEAF, 1.6)
    b += _cone(150, 22, 5, 9, "#E58FA0", "#B04A62")
    b += line(150, 31, 150, 34, "#8A6A4A", 3)
    for dx, dy in ((-11, 128), (11, 128), (-11, 146), (11, 146), (0, 137)):
        b += _cone(150 + dx, dy, 6, 10, "#F3DE8A", "#A88E2E")
    b += line(150, 182, 196, 190, "#8A6A4A", 3)
    b += _cone(206, 192, 14, 18, "#B98652", "#7A5530")
    b += leader(158, 22, 236, 22) + lbl(248, 22, "ア")
    b += leader(164, 137, 236, 137) + lbl(248, 137, "イ")
    b += leader(220, 192, 236, 192) + lbl(248, 192, "ウ")
    b += text(60, 200, "春のマツの枝", 11, SOFT)
    return svg(b, 290, 212, label="春のマツの枝の模式図。アからウの部分")


def fig_scale_vs_pistil():
    b = ""
    # 左：マツの雌花のりん片
    b += '<path d="M40,150 C30,110 45,60 80,50 C115,60 130,110 120,150 Z" fill="#E7B7C2" stroke="#9C4A5E" stroke-width="1.8"/>'
    b += f'<ellipse cx="66" cy="134" rx="9" ry="12" fill="#FFF3C4" stroke="{INK}" stroke-width="1.4"/>'
    b += f'<ellipse cx="94" cy="134" rx="9" ry="12" fill="#FFF3C4" stroke="{INK}" stroke-width="1.4"/>'
    b += leader(94, 134, 140, 110) + lbl(150, 108, "ア")
    b += text(80, 178, "マツの雌花のりん片", 11, SOFT)
    # 右：被子植物のめしべ（断面）
    cx = 240
    b += f'<ellipse cx="{cx}" cy="125" rx="24" ry="32" fill="#DDEFD3" stroke="{INK}" stroke-width="1.8"/>'
    b += line(cx, 93, cx, 40, INK, 2.5) + f'<ellipse cx="{cx}" cy="36" rx="10" ry="5" fill="#E9A23B" stroke="{INK}" stroke-width="1.4"/>'
    for y in (110, 125, 140):
        b += f'<circle cx="{cx}" cy="{y}" r="5" fill="#FFF3C4" stroke="{INK}" stroke-width="1.2"/>'
    b += leader(cx + 5, 140, 290, 150) + lbl(300, 150, "ウ")
    b += leader(cx + 22, 112, 290, 100) + lbl(300, 98, "イ")
    b += leader(cx - 9, 36, 186, 36) + lbl(176, 36, "エ")
    b += text(cx, 178, "アブラナのめしべ（断面）", 11, SOFT)
    return svg(b, 320, 190, label="マツの雌花のりん片とアブラナのめしべの断面の模式図")


FIGS_BIO = {
    "flower": fig_flower,
    "leaf_root": fig_leaf_root,
    "plant_tree": fig_plant_tree,
    "animal_tree": fig_animal_tree,
    "body_temp": fig_body_temp,
    "insect": fig_insect,
    "pine": fig_pine,
    "scale_vs_pistil": fig_scale_vs_pistil,
}
