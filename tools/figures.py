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


# ================================================================ 光：追加
def grid_lines(x0, y0, cols, rows, c, color="#D5DEE0"):
    b = ""
    for i in range(cols + 1):
        b += line(x0 + i * c, y0, x0 + i * c, y0 + rows * c, color, 1)
    for j in range(rows + 1):
        b += line(x0, y0 + j * c, x0 + cols * c, y0 + j * c, color, 1)
    return b


def person(x, y, name):
    return (f'<circle cx="{x}" cy="{y}" r="6" fill="#fff" stroke="{INK}" stroke-width="2"/>'
            + text(x + 12, y + 4, name, 13, INK, "start"))


def fig_mirror_people():
    """方眼を真上から見た図。鏡は x=4〜7、人は P(2,2) Q(5,3) R(8,2) S(6,5)"""
    c, x0, y0 = 26, 30, 26
    X = lambda i: x0 + i * c
    Y = lambda j: y0 + j * c
    b = grid_lines(x0, y0, 10, 6, c)
    b += line(X(4), Y(0), X(7), Y(0), INK, 5)
    b += text(X(5.5), Y(0) - 8, "鏡", 12, SOFT)
    for name, (i, j) in {"P": (2, 2), "Q": (5, 3), "R": (8, 2), "S": (6, 5)}.items():
        b += person(X(i), Y(j), name)
    return svg(b, 330, 200, label="方眼の上の鏡と4人P、Q、R、Sを真上から見た図")


def fig_refraction_water_air():
    P = (160, 100)
    b = f'<rect x="20" y="100" width="280" height="95" fill="{GLASS}"/>'
    b += line(20, 100, 300, 100, INK, 2)
    b += text(32, 88, "空気", 12, SOFT, "start") + text(32, 122, "水", 12, SOFT, "start")
    b += line(160, 15, 160, 190, SOFT, 1.5, dash=True)
    L = 95
    a_in = math.radians(30)
    b += ray([(P[0] - L * math.sin(a_in), P[1] + L * math.cos(a_in)), P])
    cands = {"ア": 15, "イ": 30, "ウ": 48}
    for k, deg in cands.items():
        a = math.radians(deg)
        x, y = P[0] + 85 * math.sin(a), P[1] - 85 * math.cos(a)
        b += line(P[0], P[1], x, y, INK, 1.6, ink_arrow=True)
        b += text(x + 10, y - 2, k, 13)
    return svg(b, label="水中から空気中に進む光と、空気中を進む光の候補ア〜ウ")


def fig_coin_apparent():
    """水中のコインから出た光が水面で屈折して目に届く。見かけの位置はア。"""
    coin = (100, 190)
    S = (150, 120)
    n = 1.33
    dx, dy = S[0] - coin[0], coin[1] - S[1]
    sin_w = dx / math.hypot(dx, dy)
    sin_a = n * sin_w
    cos_a = math.sqrt(1 - sin_a ** 2)
    eye = (S[0] + 120 * sin_a, S[1] - 120 * cos_a)
    t = (S[0] - coin[0]) / sin_a
    app_y = S[1] + t * cos_a           # コインの真上での見かけの位置
    b = f'<path d="M40,60 L40,240 L250,240 L250,60" fill="none" stroke="{INK}" stroke-width="2.5"/>'
    b += f'<rect x="41.5" y="120" width="207" height="118.5" fill="{GLASS}"/>'
    b += line(41, 120, 249, 120, INK, 1.5)
    b += text(232, 136, "水", 12, SOFT)
    b += f'<ellipse cx="{coin[0]}" cy="{coin[1]}" rx="15" ry="5" fill="#C9A24A" stroke="{INK}" stroke-width="1.2"/>'
    b += text(coin[0] + 22, coin[1] + 4, "イ（コインの位置）", 11, INK, "start")
    b += ray([(coin[0], coin[1]), S, eye])
    b += line(S[0], S[1], coin[0], app_y, SOFT, 1.5, dash=True)
    b += text(eye[0] + 8, eye[1] + 4, "目", 12, SOFT, "start")
    for k, y in {"ア": app_y, "ウ": 222}.items():
        b += f'<circle cx="{coin[0]}" cy="{y:.1f}" r="4.5" fill="#fff" stroke="{INK}" stroke-width="2"/>'
        b += text(coin[0] - 12, y + 5, k, 13, INK, "end")
    return svg(b, 320, 250, label="水の入った容器の底のコインと、水面で屈折して目に届く光")

def fig_lens_positions():
    cx, cy, f = 220, 90, 50
    b = line(10, cy, 310, cy, SOFT, 1.2, dash=True)
    b += lens(cx, cy, 60)
    for x, lab in ((cx - f, "焦点"), (cx + f, "焦点")):
        b += f'<circle cx="{x}" cy="{cy}" r="3.5" fill="{INK}"/>' + text(x, cy + 20, lab, 11, SOFT)
    b += line(cx - 2 * f, cy - 5, cx - 2 * f, cy + 5, INK, 2)
    b += text(cx - 2 * f, cy + 38, "焦点距離の2倍", 10, SOFT)
    for k, x in {"ア": 40, "イ": cx - 1.5 * f, "ウ": cx - 0.5 * f}.items():
        b += line(x, cy, x, cy - 28, INK, 2.5, ink_arrow=True) + text(x, cy - 36, k, 14)
    b += text(cx, 22, "凸レンズ", 11, SOFT)
    return svg(b, 320, 165, label="凸レンズと焦点、焦点距離の2倍の位置と、光源を置く位置ア〜ウ")


# ================================================================ 音
def scope(x0, y0, w, h, amp, waves, label=None):
    b = f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="6" fill="#123" />'
    for i in range(1, 6):
        b += line(x0 + w * i / 6, y0, x0 + w * i / 6, y0 + h, "#2c4a55", 1)
    for j in range(1, 4):
        b += line(x0, y0 + h * j / 4, x0 + w, y0 + h * j / 4, "#2c4a55", 1)
    pts = []
    for k in range(121):
        t = k / 120
        pts.append((x0 + 6 + (w - 12) * t, y0 + h / 2 - amp * (h / 2 - 8) * math.sin(2 * math.pi * waves * t)))
    b += '<polyline fill="none" stroke="#7FE3C8" stroke-width="2" points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + '"/>'
    if label:
        b += text(x0 + w / 2, y0 - 7, label, 14)
    return b


def fig_waves4():
    b = ""
    data = {"ア": (0.5, 3), "イ": (1.0, 3), "ウ": (0.5, 6), "エ": (0.3, 2)}
    for n, (k, (amp, w)) in enumerate(data.items()):
        x0 = 14 + (n % 2) * 154
        y0 = 26 + (n // 2) * 104
        b += scope(x0, y0, 138, 72, amp, w, k)
    b += text(160, 228, "（どれも横軸は同じ時間、縦軸は同じ目盛り）", 11, SOFT)
    return svg(b, 320, 238, label="オシロスコープに表示された4つの音の波形ア〜エ")


def fig_wave_period():
    """横10目盛り、1目盛り0.001秒。1回の振動が4目盛り（2回分を表示）。"""
    x0, y0, w, h = 30, 20, 260, 120
    b = f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
    for i in range(1, 10):
        b += line(x0 + w * i / 10, y0, x0 + w * i / 10, y0 + h, "#C9D3D6", 1)
    for j in range(1, 4):
        b += line(x0, y0 + h * j / 4, x0 + w, y0 + h * j / 4, "#C9D3D6", 1)
    pts = []
    for k in range(201):
        t = k / 200 * 8            # 0〜8目盛り
        pts.append((x0 + w * t / 10, y0 + h / 2 - 42 * math.sin(2 * math.pi * t / 4)))
    b += '<polyline fill="none" stroke="#D2553F" stroke-width="2.2" points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + '"/>'
    b += line(x0, y0 + h + 14, x0 + w * 0.1, y0 + h + 14, INK, 1.2, ink_arrow=True) + line(x0 + w * 0.1, y0 + h + 14, x0, y0 + h + 14, INK, 1.2, ink_arrow=True)
    b += text(x0 + w * 0.1 + 6, y0 + h + 18, "1目盛り＝0.001秒", 11, INK, "start", "500")
    b += text(x0 + w / 2, y0 + h + 40, "時間 →", 11, SOFT)
    return svg(b, 320, 190, label="オシロスコープの波形。横軸1目盛りは0.001秒")


def fig_monochord():
    b = f'<rect x="20" y="70" width="280" height="40" rx="4" fill="#E9D8B4" stroke="{INK}" stroke-width="1.5"/>'
    b += line(28, 78, 292, 78, INK, 1.6)
    b += text(160, 132, "弦の張りの強さは同じ。ことじの右側の弦を、同じ強さではじく。", 10, SOFT)
    for k, x in {"A": 80, "B": 160, "C": 240}.items():
        b += f'<path d="M{x-7},92 L{x},79 L{x+7},92 z" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
        b += text(x, 60, k, 14)
        b += line(x, 64, x, 74, SOFT, 1)
    return svg(b, 320, 145, label="モノコードと、ことじを置く位置A、B、C")


# ================================================================ 力
def fig_spring_two():
    x0, y0, cw, ch = 50, 16, 46, 26      # 横：0.2Nごと、縦：1cmごと
    X = lambda f: x0 + f / 0.2 * cw
    Y = lambda s: y0 + (6 - s) * ch
    b = grid_lines(x0, y0, 5, 6, 0)  # placeholder
    b = ""
    for i in range(6):
        b += line(X(i * 0.2), Y(0), X(i * 0.2), Y(6), "#D5DEE0", 1)
        b += text(X(i * 0.2), Y(0) + 16, f"{i*0.2:.1f}", 10, INK, "middle", "500")
    for j in range(7):
        b += line(X(0), Y(j), X(1.0), Y(j), "#D5DEE0", 1)
        b += text(X(0) - 6, Y(j) + 4, str(j), 10, INK, "end", "500")
    b += line(X(0), Y(0), X(1.0), Y(0), INK, 1.5) + line(X(0), Y(0), X(0), Y(6), INK, 1.5)
    b += line(X(0), Y(0), X(1.0), Y(6), "#D2553F", 2.5) + text(X(0.9) - 10, Y(5.4) - 4, "ばねa", 12, "#D2553F", "end")
    b += line(X(0), Y(0), X(1.0), Y(2), "#2F5FA8", 2.5) + text(X(1.0) - 4, Y(2) - 8, "ばねb", 12, "#2F5FA8", "end")
    b += text(X(0.5), Y(0) + 34, "ばねを引く力の大きさ〔N〕", 11, SOFT)
    b += f'<text x="14" y="{Y(3):.0f}" font-size="11" fill="{SOFT}" text-anchor="middle" transform="rotate(-90 14 {Y(3):.0f})">ばねののび〔cm〕</text>'
    return svg(b, 320, 225, label="2つのばねa、bを引く力の大きさとばねののびの関係のグラフ")


def fig_box_forces():
    b = f'<rect x="10" y="150" width="300" height="38" fill="#E9DFC9"/>' + line(10, 150, 310, 150, INK, 2)
    b += text(302, 172, "床", 11, SOFT, "end")
    b += f'<rect x="120" y="70" width="100" height="80" fill="#fff" stroke="{INK}" stroke-width="2"/>'
    b += f'<path d="M50,104 L112,104 Q120,104 120,110 Q120,116 112,116 L50,116 z" fill="#F3D6C0" stroke="{INK}" stroke-width="1.2"/>'
    b += f'<circle cx="170" cy="110" r="3.5" fill="{INK}"/>'
    # ア 重力（中心から下）
    b += line(170, 110, 170, 182, "#D2553F", 3, arrow=True) + text(180, 182, "ア", 14, INK, "start")
    # イ 垂直抗力（床との接点から上）
    b += line(200, 150, 200, 34, "#D2553F", 3, arrow=True) + text(210, 44, "イ", 14, INK, "start")
    # ウ おす力（手との接点から右）
    b += line(120, 96, 158, 96, "#D2553F", 3, arrow=True) + text(138, 88, "ウ", 14)
    # エ 摩擦力（床との接点から左）
    b += line(140, 150, 92, 150, "#D2553F", 3, arrow=True) + text(104, 142, "エ", 14)
    b += text(64, 34, "手で右向きにおしたが", 10, SOFT, "start") + text(64, 48, "箱は動かなかった", 10, SOFT, "start")
    return svg(b, 320, 196, label="床の上の箱と、箱にはたらく4つの力の矢印ア〜エ")

def fig_two_force_pairs():
    b = ""
    items = {"ア": ("same", 1.0, 1.0), "イ": ("offset", 1.0, 1.0), "ウ": ("same", 1.0, 0.5)}
    for n, (k, (kind, l1, l2)) in enumerate(items.items()):
        cx = 56 + n * 104
        cy = 86
        b += f'<rect x="{cx-16}" y="{cy-16}" width="32" height="32" fill="#fff" stroke="{INK}" stroke-width="2"/>'
        dy = 10 if kind == "offset" else 0
        b += line(cx + 16, cy - dy, cx + 16 + 30 * l1, cy - dy, "#D2553F", 3, arrow=True)
        b += line(cx - 16, cy + dy, cx - 16 - 30 * l2, cy + dy, "#D2553F", 3, arrow=True)
        b += text(cx, cy - 32, k, 15)
    b += text(160, 140, "矢印の長さは力の大きさを表している。", 11, SOFT)
    return svg(b, 320, 152, label="物体に2つの力がはたらいている3つの例ア〜ウ")

def fig_arrow_length():
    c, x0, y0 = 26, 30, 20
    b = grid_lines(x0, y0, 10, 4, c)
    b += f'<rect x="{x0+c*1}" y="{y0+c*1}" width="{c*2}" height="{c*2}" fill="#fff" stroke="{INK}" stroke-width="2"/>'
    b += f'<circle cx="{x0+c*3}" cy="{y0+c*2}" r="3.5" fill="{INK}"/>'
    b += line(x0 + c * 3, y0 + c * 2, x0 + c * 8, y0 + c * 2, "#D2553F", 3, arrow=True)
    b += text(160, y0 + c * 4 + 22, "方眼の1マスは0.5Nの力を表す", 11, SOFT)
    return svg(b, 320, 150, label="物体を引く力の矢印。方眼の1マスは0.5N")


FIGS = {
    "reflection_angles": fig_reflection_angles,
    "reflection_25": fig_reflection_25,
    "refraction_air_glass": fig_refraction_air_glass,
    "lens_parallel": fig_lens_parallel,
    "lens_image_position": fig_lens_image_position,
    "mirror_people": fig_mirror_people,
    "refraction_water_air": fig_refraction_water_air,
    "coin_apparent": fig_coin_apparent,
    "lens_positions": fig_lens_positions,
    "waves4": fig_waves4,
    "wave_period": fig_wave_period,
    "monochord": fig_monochord,
    "spring_two": fig_spring_two,
    "box_forces": fig_box_forces,
    "two_force_pairs": fig_two_force_pairs,
    "arrow_length": fig_arrow_length,
}


if __name__ == "__main__":
    import pathlib
    out = pathlib.Path("/tmp/figs")
    out.mkdir(exist_ok=True)
    for k, fn in FIGS.items():
        s = fn()
        (out / f"{k}.svg").write_text(s)
        print(k, len(s.encode()), "bytes")
