"""図つき問題の図（SVG）を作る。
教科書の図は写さず、ここで新しく描く。1つの図は数KB程度。
"""
import math

RAY = "#D2553F"      # 光
INK = "#16232B"      # 線・文字
SOFT = "#5C6E76"     # 補助線
GLASS = "#DCEFF5"    # ガラス・水
FONT = 'font-family="-apple-system, \'Hiragino Kaku Gothic ProN\', \'Noto Sans JP\', sans-serif"'


def svg(body, w=320, h=200, label=""):
    return (
        f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{label}" {FONT}>'
        '<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" '
        f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{RAY}"/></marker>'
        '<marker id="ak" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" '
        f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker></defs>'
        + body + "</svg>"
    )


def line(x1, y1, x2, y2, color=INK, w=2, dash=False, arrow=False, ink_arrow=False):
    d = ' stroke-dasharray="5 4"' if dash else ""
    m = ' marker-end="url(#ah)"' if arrow else (' marker-end="url(#ak)"' if ink_arrow else "")
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{w}"{d}{m}/>'


def ray(points, arrow_at_mid=True):
    """折れ線の光。各区間の途中に矢印をつける。"""
    out = ""
    for (x1, y1), (x2, y2) in zip(points, points[1:]):
        out += line(x1, y1, x2, y2, RAY, 2.5)
        if arrow_at_mid:
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            ux, uy = (x2 - x1), (y2 - y1)
            n = math.hypot(ux, uy)
            out += line(mx - ux / n * 6, my - uy / n * 6, mx + ux / n * 2, my + uy / n * 2, RAY, 2.5, arrow=True)
    return out


def text(x, y, s, size=13, color=INK, anchor="middle", weight="600"):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>'


def arc(cx, cy, r, a1, a2, color=INK):
    """角度は数学の向き（右=0°、上=90°）。画面のy軸は下向きなので変換する。"""
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy - r * math.sin(math.radians(a1))
    x2, y2 = cx + r * math.cos(math.radians(a2)), cy - r * math.sin(math.radians(a2))
    large = 1 if abs(a2 - a1) > 180 else 0
    sweep = 0 if a2 > a1 else 1
    return f'<path d="M{x1:.1f},{y1:.1f} A{r},{r} 0 {large} {sweep} {x2:.1f},{y2:.1f}" fill="none" stroke="{color}" stroke-width="1.5"/>'


def mirror(x1, x2, y):
    out = line(x1, y, x2, y, INK, 3)
    for x in range(int(x1) + 6, int(x2), 12):
        out += line(x, y + 2, x - 8, y + 12, SOFT, 1.2)
    return out + text(x2 - 4, y + 26, "鏡", 12, SOFT, "end")


def deg_from_vertical(dx, dy):
    return math.degrees(math.atan2(abs(dx), abs(dy)))


# ---------------------------------------------------------------- 反射の角 a〜d
def fig_reflection_angles():
    P = (160, 150)
    S = (85, 40)
    E = (235, 40)
    th = deg_from_vertical(P[0] - S[0], P[1] - S[1])  # 法線からの角
    b = ""
    b += mirror(30, 290, 150)
    b += line(160, 25, 160, 150, SOFT, 1.5, dash=True)
    b += text(160, 18, "鏡の面に垂直な線", 12, SOFT)
    b += ray([S, P, E])
    b += f'<circle cx="{S[0]}" cy="{S[1]}" r="6" fill="#F4B942"/>' + text(S[0] - 10, S[1] - 10, "光源", 12, SOFT)
    b += text(E[0] + 8, E[1] - 8, "目", 12, SOFT)
    # 角の印（a:入射光と鏡  b:入射光と垂線  c:垂線と反射光  d:反射光と鏡）
    b += arc(160, 150, 44, 180 - (90 - th), 180)
    b += arc(160, 150, 30, 90, 90 + th)
    b += arc(160, 150, 30, 90 - th, 90)
    b += arc(160, 150, 44, 0, 90 - th)
    b += text(106, 140, "a", 14) + text(148, 108, "b", 14) + text(172, 108, "c", 14) + text(214, 140, "d", 14)
    return svg(b, label="鏡で反射する光の道筋と、4つの角a〜d")


# ---------------------------------------------------------------- 鏡の面と25°
def fig_reflection_25():
    P = (160, 150)
    L = 130
    S = (P[0] - L * math.cos(math.radians(25)), P[1] - L * math.sin(math.radians(25)))
    E = (P[0] + L * math.cos(math.radians(25)), P[1] - L * math.sin(math.radians(25)))
    b = mirror(20, 300, 150)
    b += ray([S, P, E])
    b += arc(160, 150, 52, 155, 180)
    b += text(96, 142, "25°", 13)
    b += text(S[0] + 4, S[1] - 10, "光", 12, SOFT)
    return svg(b, label="鏡の面と25°の角をなして入射する光")


# ---------------------------------------------------------------- 空気→ガラスの屈折
def fig_refraction_air_glass():
    P = (160, 100)
    b = f'<rect x="20" y="100" width="280" height="95" fill="{GLASS}"/>'
    b += line(20, 100, 300, 100, INK, 2)
    b += text(32, 88, "空気", 12, SOFT, "start") + text(32, 122, "ガラス", 12, SOFT, "start")
    b += line(160, 15, 160, 190, SOFT, 1.5, dash=True)
    b += ray([(75, 20), P])
    # 候補（ガラスの中を進む光）
    cands = {
        "ア": (120, 185),              # 垂線の反対側へ（ありえない）
        "イ": (160 + 85 * math.tan(math.radians(28)), 185),  # 垂線に近づく（正解）
        "ウ": (160 + 85 * (85 / 80), 185),                  # まっすぐ（そのまま直進）
        "エ": (295, 100 + 135 / math.tan(math.radians(64))),  # 垂線から遠ざかる
    }
    for k, (x, y) in cands.items():
        b += line(160, 100, x, y, INK, 1.6, ink_arrow=True)
        b += text(x + (10 if k != "ア" else -10), y + (2 if k != "エ" else -6), k, 13)
    return svg(b, label="空気からガラスに入る光と、ガラスの中を進む光の候補ア〜エ")


# ---------------------------------------------------------------- 凸レンズの基本
def lens(cx, cy, h=70):
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="9" ry="{h}" fill="{GLASS}" stroke="{INK}" stroke-width="1.5"/>')


def axis_with_foci(cx, cy, f, x1=15, x2=305, two_f=False):
    b = line(x1, cy, x2, cy, SOFT, 1.2, dash=True)
    for x in (cx - f, cx + f):
        b += f'<circle cx="{x}" cy="{cy}" r="3.5" fill="{INK}"/>' + text(x, cy + 18, "焦点", 12, SOFT)
    if two_f:
        for x in (cx - 2 * f, cx + 2 * f):
            b += line(x, cy - 4, x, cy + 4, INK, 1.5)
    return b


def fig_lens_parallel():
    cx, cy, f = 150, 110, 60
    b = axis_with_foci(cx, cy, f)
    b += lens(cx, cy)
    b += ray([(20, 70), (cx, 70)])
    cands = {
        "ア": (cx + 140, 70),                         # そのまま平行
        "イ": (cx + 140, 70 + 40 / f * 140),          # 焦点を通る（正解）
        "ウ": (cx + 140, 70 - 25),                    # 上へ広がる
    }
    for k, (x, y) in cands.items():
        b += line(cx, 70, x, y, INK, 1.6, ink_arrow=True)
        b += text(x + 10, y + 5, k, 13)
    b += text(cx, 26, "凸レンズ", 12, SOFT)
    return svg(b, label="光軸に平行に凸レンズに入る光と、レンズを通ったあとの光の候補ア〜ウ")


def fig_lens_image_position():
    cx, cy, f = 130, 115, 50
    u, h = 110, 30
    sx = cx - u
    v = u * f / (u - f)            # 約91.7
    m = v / u
    ix = cx + v                    # 実像ができる位置
    b = line(10, cy, 310, cy, SOFT, 1.2, dash=True)
    for x in (cx - f, cx + f):
        b += f'<circle cx="{x}" cy="{cy}" r="3.5" fill="{INK}"/>' + text(x, cy - 10, "焦点", 12, SOFT)
    b += lens(cx, cy, 72)
    b += line(sx, cy, sx, cy - h, INK, 3, ink_arrow=True) + text(sx + 2, cy + 18, "光源", 12, SOFT)
    slope = h / f
    end_x = 305
    b += ray([(sx, cy - h), (cx, cy - h)])
    b += line(cx, cy - h, end_x, cy - h + slope * (end_x - cx), RAY, 2.5, arrow=True)
    pts = {"ア": ix - 30, "イ": ix, "ウ": ix + 35}
    for k, x in pts.items():
        y = cy - h + slope * (x - cx)
        b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="#fff" stroke="{INK}" stroke-width="2"/>'
        b += text(x + 14, y + 2, k, 13)
    return svg(b, label="光源の先端から出て光軸に平行に進む光の道筋と、点ア〜ウ")


FIGS = {
    "reflection_angles": fig_reflection_angles,
    "reflection_25": fig_reflection_25,
    "refraction_air_glass": fig_refraction_air_glass,
    "lens_parallel": fig_lens_parallel,
    "lens_image_position": fig_lens_image_position,
}


if __name__ == "__main__":
    import pathlib
    out = pathlib.Path("/tmp/figs")
    out.mkdir(exist_ok=True)
    for k, fn in FIGS.items():
        s = fn()
        (out / f"{k}.svg").write_text(s)
        print(k, len(s.encode()), "bytes")
