"""Christmas Tree - cay thong Noel 3D xoay bang Python (chi dung thu vien co san: tkinter).

Chay:  python christmas_tree.py
Thoat: nhan Esc hoac dong cua so.
"""
import math
import random
import tkinter as tk

W, H = 640, 720          # kich thuoc cua so
CX, BASE_Y, TOP_Y = W // 2, 610, 150
TREE_R = 190             # ban kinh day cay
CELL = 5                 # kich thuoc "o" mosaic cua tang la
TIERS = 5
SPEED = 0.6              # toc do xoay (rad/giay)
GROW_TIME = 3.5          # giay de cay "moc" tu tren xuong

random.seed(7)


def radius(h):
    """Ban kinh cay tai do cao h (0 = ngon, 1 = goc), dang bac thang theo tang."""
    t = h * TIERS
    k = min(int(t), TIERS - 1)
    f = t - k
    return TREE_R * (k + 0.3 + 0.7 * f) / TIERS


# ----- du lieu tinh (tao 1 lan) -----
LEAVES = []
for _ in range(6000):
    h = random.random() ** 0.8
    LEAVES.append((h, random.uniform(0, math.tau), random.random() ** 0.4, random.random()))

ORN_COLORS = ["#e02e2e", "#f2b632", "#3a7bd5", "#ef6fa6", "#e8e8f0"]
ORNAMENTS = [(random.uniform(0.1, 0.95), random.uniform(0, math.tau), random.choice(ORN_COLORS))
             for _ in range(38)]
LIGHTS = [(s / 140, s / 140 * 26, random.random() * 6) for s in range(140)]
GIFTS = [(a, c, r) for a, c, r in [
    (0.4, "#8a3fc7", "#f2b632"), (1.3, "#d93a2e", "#f5e6b0"), (2.2, "#2f6fd6", "#f2b632"),
    (3.1, "#2fa65a", "#f5e6b0"), (4.1, "#e8903a", "#d93a2e"), (5.2, "#d93a2e", "#f2b632")]]
SNOW = [[random.uniform(0, W), random.uniform(0, H), random.uniform(25, 70), random.choice([1, 2, 2, 3])]
        for _ in range(130)]


def project(x, y, z, ang):
    """Xoay quanh truc Y roi chieu len man hinh (nhin hoi tu tren xuong)."""
    c, s = math.cos(ang), math.sin(ang)
    rx, rz = x * c - z * s, x * s + z * c
    return CX + rx, y + rz * 0.22, rz


def frame(t):
    """Tra ve danh sach primitive da sap theo do sau: (z, kind, coords, color)."""
    ang = t * SPEED
    grow = min(1.0, t / GROW_TIME)
    grow = 1 - (1 - grow) ** 3
    items = []

    def y_of(h):
        return TOP_Y + h * (BASE_Y - TOP_Y)

    # tuyet duoi goc cay
    items.append((-999, "oval", (CX - 255, BASE_Y - 55, CX + 255, BASE_Y + 75), "#c9ced8"))
    items.append((-998, "oval", (CX - 225, BASE_Y - 40, CX + 225, BASE_Y + 55), "#eef1f6"))

    # la thong (o mosaic, moi o chi giu diem gan nhat de nhe may)
    cells = {}
    for h, phi, rr, sh in LEAVES:
        if h > grow:
            continue
        r = radius(h) * rr
        x, y, z = project(r * math.cos(phi), y_of(h), r * math.sin(phi), ang)
        x, y = round(x / CELL) * CELL, round(y / CELL) * CELL
        if (x, y) in cells and cells[(x, y)][0] >= z:
            continue
        light = 0.6 + 0.4 * (z + TREE_R) / (2 * TREE_R)
        g = int((120 + 120 * sh) * light)
        col = "#%02x%02x%02x" % (int(30 * light), min(255, g), int(55 * light))
        cells[(x, y)] = (z, "rect", (x, y, x + CELL - 1, y + CELL - 1), col)
    items.extend(cells.values())

    # day den nhap nhay quan quanh cay
    for s, turns, ph in LIGHTS:
        if s > grow:
            continue
        r = radius(s) + 4
        x, y, z = project(r * math.cos(turns), y_of(s), r * math.sin(turns), ang)
        on = math.sin(t * 4 + ph) > -0.2
        col = ["#ffe45a", "#ff5a5a", "#6ad0ff", "#ffffff"][int(ph) % 4] if on else "#4a3a1a"
        items.append((z + 5, "oval", (x - 3, y - 3, x + 3, y + 3), col))

    # day trang tri do
    for i in range(240):
        s = i / 240
        if s > grow:
            continue
        r = radius(s) + 2
        x, y, z = project(r * math.cos(s * 16), y_of(s) + 3, r * math.sin(s * 16), ang)
        items.append((z + 4, "rect", (x - 2, y - 2, x + 2, y + 2), "#d62e4a"))

    # qua chau
    for h, phi, col in ORNAMENTS:
        if h > grow:
            continue
        r = radius(h) + 3
        x, y, z = project(r * math.cos(phi), y_of(h), r * math.sin(phi), ang)
        d = 9 if z > 0 else 7
        if z < 0:
            col = "#" + "".join("%02x" % (int(int(col[i:i + 2], 16) * 0.55)) for i in (1, 3, 5))
        items.append((z + 8, "oval", (x - d, y - d, x + d, y + d), col))
        if z > 0:
            items.append((z + 9, "oval", (x - 4, y - 5, x - 1, y - 2), "#ffffff"))

    # hop qua quay quanh goc cay
    for a, body, ribbon in GIFTS:
        x, y, z = project(math.cos(a) * 215, BASE_Y + 12, math.sin(a) * 215, ang)
        w, hh = 44, 38
        items.append((z + 20, "rect", (x - w / 2, y - hh, x + w / 2, y), body))
        items.append((z + 21, "rect", (x - 4, y - hh, x + 4, y), ribbon))
        items.append((z + 21, "rect", (x - w / 2, y - hh / 2 - 3, x + w / 2, y - hh / 2 + 3), ribbon))
        items.append((z + 22, "poly", (x - 12, y - hh, x, y - hh - 12, x + 12, y - hh), ribbon))

    # ngoi sao tren dinh (xoay 3D gia)
    sx = max(0.35, abs(math.cos(ang * 2)))
    pulse = 1 + 0.08 * math.sin(t * 5)
    pts = []
    for i in range(10):
        rad = (26 if i % 2 == 0 else 11) * pulse
        a = -math.pi / 2 + i * math.pi / 5
        pts += [CX + math.cos(a) * rad * sx, TOP_Y - 8 + math.sin(a) * rad]
    if grow > 0.97:
        items.append((999, "poly", tuple(pts), "#ffd23a"))
    items.sort(key=lambda it: it[0])
    return items


def draw_snow(draw_dot, dt):
    for p in SNOW:
        p[1] += p[2] * dt
        p[0] += math.sin(p[1] / 40 + p[2]) * 0.3
        if p[1] > H:
            p[0], p[1] = random.uniform(0, W), -4
        draw_dot(p[0], p[1], p[3])


def main():
    import time
    root = tk.Tk()
    root.title("Christmas Tree")
    root.resizable(False, False)
    cv = tk.Canvas(root, width=W, height=H, bg="black", highlightthickness=0)
    cv.pack()
    root.bind("<Escape>", lambda e: root.destroy())
    start = last = time.time()

    def tick():
        nonlocal last
        now = time.time()
        dt, last = now - last, now
        cv.delete("all")
        draw_snow(lambda x, y, r: cv.create_oval(x, y, x + r, y + r, fill="white", outline=""), dt)
        for _, kind, c, col in frame(now - start):
            if kind == "rect":
                cv.create_rectangle(*c, fill=col, outline="")
            elif kind == "oval":
                cv.create_oval(*c, fill=col, outline="")
            else:
                cv.create_polygon(*c, fill=col, outline="")
        root.after(16, tick)

    tick()
    root.mainloop()


if __name__ == "__main__":
    main()
