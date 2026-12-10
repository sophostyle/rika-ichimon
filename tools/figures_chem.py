"""単元2（身のまわりの物質）の図。教科書の図は写さず、ここで新しく描く。"""
from figures import svg, line, text, INK, SOFT, GLASS, RAY

WATER = "#BFE0EE"
GAS = "#F7E7B4"
FLAME = "#4A90D9"


def lbl(x, y, s, size=15):
    return text(x, y + 5, s, size, INK, "middle", "700")


def tube(x, y, w, h, fill=None, fill_from=None):
    """上が開いた（または下が開いた）試験管。fill_from は液面のy。"""
    o = ""
    if fill and fill_from is not None:
        o += f'<rect x="{x}" y="{fill_from}" width="{w}" height="{y + h - fill_from}" fill="{fill}"/>'
    o += f'<path d="M{x},{y} L{x},{y + h} L{x + w},{y + h} L{x + w},{y}" fill="none" stroke="{INK}" stroke-width="1.8"/>'
    return o


# ---------------------------------------------------------------- 気体の集め方
def fig_gas_collect():
    b = ""
    # ア 水上置換法
    b += f'<rect x="12" y="120" width="96" height="60" fill="{WATER}" stroke="{INK}" stroke-width="1.8"/>'
    b += f'<path d="M58,60 L58,170 L76,170 L76,60 Z" fill="{GAS}" stroke="{INK}" stroke-width="1.8"/>'
    b += f'<rect x="58" y="128" width="18" height="42" fill="{WATER}"/>'
    b += f'<path d="M58,60 L58,170 M76,60 L76,170 M58,60 L76,60" fill="none" stroke="{INK}" stroke-width="1.8"/>'
    b += line(14, 100, 34, 100, INK, 3) + line(34, 100, 34, 165, INK, 3) + line(34, 165, 62, 165, INK, 3)
    for y in (150, 140):
        b += f'<circle cx="67" cy="{y}" r="3" fill="#fff" stroke="{INK}" stroke-width="1"/>'
    b += text(20, 92, "気体", 11, SOFT, "start")
    b += lbl(60, 198, "ア")
    # イ 上方置換法（試験管の口が下）
    b += f'<path d="M150,30 L150,150 M168,30 L168,150 M150,30 L168,30" fill="none" stroke="{INK}" stroke-width="1.8"/>'
    b += line(159, 175, 159, 55, INK, 3) + line(130, 175, 159, 175, INK, 3)
    b += text(128, 168, "気体", 11, SOFT, "start")
    b += line(159, 56, 159, 48, SOFT, 1.2, ink_arrow=True)
    b += lbl(159, 198, "イ")
    # ウ 下方置換法（試験管の口が上）
    b += f'<path d="M240,40 L240,165 L258,165 L258,40" fill="none" stroke="{INK}" stroke-width="1.8"/>'
    b += line(249, 30, 249, 150, INK, 3) + line(249, 30, 290, 30, INK, 3)
    b += text(296, 34, "気体", 11, SOFT, "start")
    b += line(249, 148, 249, 156, SOFT, 1.2, ink_arrow=True)
    b += lbl(249, 198, "ウ")
    return svg(b, 320, 212, label="気体の集め方ア・イ・ウの図")


# ---------------------------------------------------------------- ガスバーナー
def fig_burner():
    b = ""
    b += '<ellipse cx="120" cy="196" rx="70" ry="12" fill="#3E5F8A" stroke="#22344D" stroke-width="1.5"/>'
    b += f'<rect x="108" y="40" width="24" height="152" fill="#C9D3D8" stroke="{INK}" stroke-width="1.5"/>'
    # 空気調節ねじ（上）
    b += f'<rect x="98" y="110" width="44" height="16" rx="3" fill="#8FA3AD" stroke="{INK}" stroke-width="1.5"/>'
    # ガス調節ねじ（下）
    b += f'<rect x="98" y="140" width="44" height="16" rx="3" fill="#8FA3AD" stroke="{INK}" stroke-width="1.5"/>'
    # ガス管・コック
    b += f'<rect x="132" y="168" width="70" height="12" fill="#C9D3D8" stroke="{INK}" stroke-width="1.5"/>'
    b += f'<rect x="168" y="158" width="10" height="10" fill="#E07A3F" stroke="{INK}" stroke-width="1.2"/>'
    b += text(214, 178, "ガス", 11, SOFT, "start")
    b += line(142, 118, 228, 100, SOFT, 1.2) + lbl(240, 98, "ア")
    b += line(142, 148, 228, 140, SOFT, 1.2) + lbl(240, 138, "イ")
    return svg(b, 280, 214, label="ガスバーナーの図。上のねじア、下のねじイ")


# ---------------------------------------------------------------- 溶解度曲線
KNO3 = [(0, 13.3), (10, 22.0), (20, 31.6), (30, 45.6), (40, 63.9), (50, 85.2), (60, 109.2), (70, 138.0), (80, 168.8)]
NACL = [(0, 37.6), (10, 37.7), (20, 37.8), (30, 38.0), (40, 38.3), (50, 38.6), (60, 39.0), (70, 39.4), (80, 40.0)]


def _smooth(pts, X, Y):
    xy = [(X(t), Y(v)) for t, v in pts]
    d = f"M{xy[0][0]:.1f},{xy[0][1]:.1f}"
    for i in range(1, len(xy)):
        p0 = xy[i - 2] if i >= 2 else xy[i - 1]
        p1, p2 = xy[i - 1], xy[i]
        p3 = xy[i + 1] if i + 1 < len(xy) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"
    return d


def fig_solubility():
    x0, y0, w, h = 50, 200, 250, 180
    X = lambda t: x0 + t / 80 * w          # noqa: E731
    Y = lambda v: y0 - v / 180 * h         # noqa: E731
    b = ""
    for t in range(0, 81, 10):
        b += line(X(t), y0, X(t), y0 - h, "#D5DEE0", 1)
        b += text(X(t), y0 + 16, str(t), 10, SOFT)
    for v in range(0, 181, 20):
        b += line(x0, Y(v), x0 + w, Y(v), "#D5DEE0", 1)
        b += text(x0 - 6, Y(v) + 4, str(v), 10, SOFT, "end")
    b += line(x0, y0, x0 + w, y0, INK, 1.5) + line(x0, y0, x0, y0 - h, INK, 1.5)
    b += f'<path d="{_smooth(KNO3, X, Y)}" fill="none" stroke="{RAY}" stroke-width="2.5"/>'
    b += f'<path d="{_smooth(NACL, X, Y)}" fill="none" stroke="{FLAME}" stroke-width="2.5"/>'
    b += text(X(52), Y(120), "A", 15, RAY, "middle", "700")
    b += text(X(74), Y(28), "B", 15, FLAME, "middle", "700")
    b += text(x0 + w, y0 + 32, "水の温度〔℃〕", 11, SOFT, "end")
    b += text(8, 14, "水100gにとける質量〔g〕", 11, SOFT, "start")
    return svg(b, 320, 236, label="2つの物質AとBの溶解度曲線")


# ---------------------------------------------------------------- 水を加熱したときの温度
def fig_water_heating():
    x0, y0 = 46, 180
    X = lambda m: x0 + m * 13              # noqa: E731
    Y = lambda c: y0 - (c + 20) * 1.2      # noqa: E731
    b = ""
    b += line(x0, y0, x0 + 260, y0, INK, 1.5, ink_arrow=True) + line(x0, y0, x0, 20, INK, 1.5, ink_arrow=True)
    for c in (0, 100):
        b += line(x0, Y(c), x0 + 250, Y(c), "#D5DEE0", 1, dash=True)
        b += text(x0 - 6, Y(c) + 4, str(c), 11, SOFT, "end")
    pts = [(0, -20), (2, 0), (5, 0), (12, 100), (17, 100), (19, 118)]
    d = "M" + " L".join(f"{X(m):.1f},{Y(c):.1f}" for m, c in pts)
    b += f'<path d="{d}" fill="none" stroke="{RAY}" stroke-width="2.5"/>'
    for (m, c), (dx, dy), s in zip([(1, -10), (3.5, 0), (8.5, 50), (14.5, 100), (18, 109)],
                                   [(14, 6), (0, -14), (-14, 8), (0, -14), (16, 8)], ["ア", "イ", "ウ", "エ", "オ"]):
        b += lbl(X(m) + dx, Y(c) + dy, s, 14)
    b += text(x0 + 258, y0 + 18, "熱した時間", 11, SOFT, "end")
    b += text(12, 14, "温度〔℃〕", 11, SOFT, "start")
    return svg(b, 320, 200, label="氷を加熱したときの温度変化のグラフ。アからオの区間")


# ---------------------------------------------------------------- 純粋な物質と混合物の加熱
def fig_pure_vs_mix():
    x0, y0 = 46, 180
    X = lambda m: x0 + m * 17              # noqa: E731
    Y = lambda c: y0 - (c - 20) * 1.7      # noqa: E731
    b = ""
    b += line(x0, y0, x0 + 260, y0, INK, 1.5, ink_arrow=True) + line(x0, y0, x0, 20, INK, 1.5, ink_arrow=True)
    for c in (40, 60, 80, 100):
        b += line(x0, Y(c), x0 + 250, Y(c), "#D5DEE0", 1)
        b += text(x0 - 6, Y(c) + 4, str(c), 10, SOFT, "end")
    a = [(0, 24), (2, 38), (4, 54), (6, 70), (7.5, 78), (14, 78)]
    m = [(0, 24), (2, 36), (4, 54), (5, 72), (6, 80), (8, 84), (10, 88), (12, 92), (14, 95)]
    b += f'<path d="M{" L".join(f"{X(p):.1f},{Y(q):.1f}" for p, q in a)}" fill="none" stroke="{RAY}" stroke-width="2.5"/>'
    b += f'<path d="{_smooth(m, X, Y)}" fill="none" stroke="{FLAME}" stroke-width="2.5" stroke-dasharray="6 3"/>'
    b += text(X(13.5), Y(78) + 18, "A", 15, RAY, "middle", "700")
    b += text(X(13.5), Y(95) - 8, "B", 15, FLAME, "middle", "700")
    b += text(x0 + 258, y0 + 30, "熱した時間〔分〕", 11, SOFT, "end")
    for t in (0, 4, 8, 12):
        b += text(X(t), y0 + 14, str(t), 10, SOFT)
    b += text(12, 14, "温度〔℃〕", 11, SOFT, "start")
    return svg(b, 320, 214, label="2つの液体AとBを加熱したときの温度変化のグラフ")


# ---------------------------------------------------------------- メスシリンダーの読み
def fig_cylinder():
    b = ""
    x, w = 120, 60
    top, bot = 20, 200          # 60 cm3 → y=20, 50 cm3 → y=200（1cm3 = 18px）
    Y = lambda v: bot - (v - 50) * 18      # noqa: E731
    level = 56.5
    yl = Y(level)
    b += f'<rect x="{x}" y="{yl}" width="{w}" height="{bot + 10 - yl}" fill="{WATER}"/>'
    b += f'<path d="M{x},{yl - 7} Q{x + w / 2},{yl + 9} {x + w},{yl - 7}" fill="{WATER}" stroke="{FLAME}" stroke-width="1.5"/>'
    b += f'<rect x="{x}" y="{yl - 8}" width="{w}" height="2" fill="#fff" opacity="0"/>'
    b += line(x, 10, x, bot + 10, INK, 2) + line(x + w, 10, x + w, bot + 10, INK, 2)
    for v in range(50, 61):
        yy = Y(v)
        long = v % 5 == 0
        b += line(x, yy, x + (28 if long else 16), yy, INK, 1.4)
        if long:
            b += text(x + 34, yy + 4, str(v), 12, INK, "start", "700")
    # 目
    for s, ey in (("ア", yl - 60), ("イ", yl + 1), ("ウ", yl + 60)):
        b += f'<ellipse cx="44" cy="{ey}" rx="12" ry="7" fill="#fff" stroke="{INK}" stroke-width="1.4"/>'
        b += f'<circle cx="48" cy="{ey}" r="3.5" fill="{INK}"/>'
        b += line(58, ey, x - 4, yl + 1, SOFT, 1, dash=True)
        b += lbl(18, ey, s, 14)
    b += text(x + w + 8, bot + 6, "単位：cm³", 10, SOFT, "start")
    return svg(b, 260, 220, label="メスシリンダーの液面と目の位置ア・イ・ウ")


# ---------------------------------------------------------------- 粒子のモデル
def fig_particles():
    b = ""
    box = lambda x: f'<rect x="{x}" y="20" width="84" height="84" fill="#F6FAFB" stroke="{INK}" stroke-width="1.5"/>'  # noqa: E731
    dot = lambda x, y: f'<circle cx="{x}" cy="{y}" r="7" fill="{FLAME}" stroke="#2A5E92" stroke-width="1"/>'  # noqa: E731
    # ア：気体（ばらばら）
    b += box(12)
    for x, y in [(26, 34), (78, 44), (44, 70), (86, 90), (30, 96), (62, 30)]:
        b += dot(x, y)
    b += lbl(54, 124, "ア")
    # イ：固体（規則正しく）
    b += box(118)
    for i in range(4):
        for j in range(4):
            b += dot(134 + i * 17, 38 + j * 17)
    b += lbl(160, 124, "イ")
    # ウ：液体（すき間少しあり、不規則）
    b += box(224)
    for x, y in [(238, 60), (256, 54), (274, 62), (292, 56), (246, 78), (264, 74), (284, 80), (238, 96), (258, 94), (278, 97), (298, 92)]:
        b += dot(x, y)
    b += lbl(266, 124, "ウ")
    return svg(b, 320, 140, label="粒子のモデルア・イ・ウ")


# ---------------------------------------------------------------- 蒸留装置（温度計の位置）
def fig_distill():
    b = ""
    cx, cy = 110, 150
    b += f'<circle cx="{cx}" cy="{cy}" r="40" fill="#fff" stroke="{INK}" stroke-width="1.8"/>'
    b += f'<path d="M{cx - 38},{cy + 12} A40,40 0 0 0 {cx + 38},{cy + 12} Z" fill="{WATER}"/>'
    b += f'<path d="M{cx - 10},{cy - 39} L{cx - 10},40 M{cx + 10},{cy - 39} L{cx + 10},{80}" fill="none" stroke="{INK}" stroke-width="1.8"/>'
    b += f'<path d="M{cx + 10},80 L230,120 M{cx + 10},94 L228,132" fill="none" stroke="{INK}" stroke-width="1.8"/>'
    b += line(cx - 10, 40, cx + 10, 40, INK, 1.8)
    b += text(240, 136, "→ 試験管へ", 11, SOFT, "start")
    # 温度計の球部の候補
    for s, y in (("ア", 58), ("イ", 86), ("ウ", 178)):
        b += f'<circle cx="{cx}" cy="{y}" r="4" fill="#fff" stroke="{RAY}" stroke-width="1.8"/>'
        b += line(cx - 4, y, 46, y, SOFT, 1) + lbl(36, y, s, 14)
    b += text(cx, cy + 58, "枝つきフラスコ（水とエタノールの混合物）", 10, SOFT)
    b += text(250, 96, "枝", 11, SOFT, "start")
    return svg(b, 320, 220, label="枝つきフラスコと、温度計の球部を置く位置ア・イ・ウ")


# ---------------------------------------------------------------- ろ過
def _filter(x, ok):
    o = ""
    o += f'<path d="M{x},40 L{x + 70},40 L{x + 40},90 L{x + 30},90 Z" fill="#F6FAFB" stroke="{INK}" stroke-width="1.6"/>'
    tip_x = x + 52 if ok else x + 35
    o += f'<path d="M{x + 30},90 L{x + 30},140 L{tip_x},152 M{x + 40},90 L{x + 40},138" fill="none" stroke="{INK}" stroke-width="1.6"/>' if ok else \
        f'<path d="M{x + 30},90 L{x + 30},150 M{x + 40},90 L{x + 40},150" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    # ビーカー
    o += f'<path d="M{x + 2},120 L{x + 2},196 L{x + 54},196 L{x + 54},120" fill="none" stroke="{INK}" stroke-width="1.6"/>' if ok else \
        f'<path d="M{x + 6},120 L{x + 6},196 L{x + 64},196 L{x + 64},120" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    # ガラス棒
    if ok:
        o += line(x + 80, 4, x + 50, 52, INK, 3)
    return o


def fig_filter():
    b = _filter(40, True) + lbl(75, 212, "ア")
    b += _filter(190, False) + lbl(225, 212, "イ")
    return svg(b, 320, 226, label="ろ過のしかたア・イ")


FIGS_CHEM = {
    "gas_collect": fig_gas_collect,
    "burner": fig_burner,
    "solubility": fig_solubility,
    "water_heating": fig_water_heating,
    "pure_vs_mix": fig_pure_vs_mix,
    "cylinder": fig_cylinder,
    "particles": fig_particles,
    "distill": fig_distill,
    "filter": fig_filter,
}
