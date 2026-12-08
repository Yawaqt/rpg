"""Illustrated ink-on-black maps for the vignettes (Kingdom-Death-like mood: bone-white ink, darkness, lantern glow).
Draws in a 10x scaled coordinate space so map node coordinates (0..w, 0..h) line up when the SVG is stretched over the map."""
import json, math, random, os

OUT = "/home/claude/rpg/assets/maps"
INK = "#d8cfbd"; DIM = "#8f8574"; BLOOD = "#7a1d15"; GLOW = "#e0a24a"; BG = "#090807"
os.makedirs(OUT, exist_ok=True)


class Pic:
    def __init__(s, w, h, seed):
        s.W, s.H, s.r, s.el = w * 10, h * 10, random.Random(seed), []

    def j(s, a=1.0):
        return s.r.uniform(-a, a)

    def add(s, x):
        s.el.append(x)

    def line(s, pts, w=1.4, c=INK, o=0.85, jit=1.2, passes=2, f="rough"):
        for _ in range(passes):
            d = "M" + " L".join(f"{x + s.j(jit):.1f},{y + s.j(jit):.1f}" for x, y in pts)
            s.add(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w * s.r.uniform(.75, 1.1):.2f}" stroke-linecap="round" stroke-linejoin="round" opacity="{o}" filter="url(#{f})"/>')

    def curve(s, pts, **k):
        """Catmull-Rom through pts, sampled."""
        out = []
        P = [pts[0]] + pts + [pts[-1]]
        for i in range(1, len(P) - 2):
            p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
            for t in [x / 8 for x in range(8)]:
                t2, t3 = t * t, t * t * t
                out.append(tuple(.5 * ((2 * p1[a]) + (-p0[a] + p2[a]) * t + (2 * p0[a] - 5 * p1[a] + 4 * p2[a] - p3[a]) * t2 + (-p0[a] + 3 * p1[a] - 3 * p2[a] + p3[a]) * t3) for a in (0, 1)))
        out.append(pts[-1])
        s.line(out, **k)

    def hatch(s, cx, cy, rx, ry, ang=-35, gap=7, o=.35, w=.9):
        """Hatch inside an ellipse."""
        a = math.radians(ang)
        ca, sa = math.cos(a), math.sin(a)
        R = max(rx, ry)
        k = -R
        while k < R:
            pts = []
            for t in (-R, R):
                x, y = cx + t * ca - k * sa, cy + t * sa + k * ca
                pts.append((x, y))
            # clip line to ellipse by sampling
            seg = [(x, y) for x, y in [(pts[0][0] + (pts[1][0] - pts[0][0]) * u / 30, pts[0][1] + (pts[1][1] - pts[0][1]) * u / 30) for u in range(31)] if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1]
            if len(seg) > 1:
                s.line([seg[0], seg[-1]], w=w, o=o * s.r.uniform(.6, 1), jit=.6, passes=1)
            k += gap * s.r.uniform(.8, 1.2)

    def stipple(s, cx, cy, rx, ry, n, o=.5, rmax=1.3, c=INK):
        for _ in range(n):
            a, d = s.r.uniform(0, 6.283), math.sqrt(s.r.random())
            s.add(f'<circle cx="{cx + math.cos(a) * rx * d:.1f}" cy="{cy + math.sin(a) * ry * d:.1f}" r="{s.r.uniform(.3, rmax):.2f}" fill="{c}" opacity="{o * s.r.uniform(.4, 1):.2f}"/>')

    def glow(s, x, y, r, o=.55):
        s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#glow)" opacity="{o}"/>')

    # ---------- motifs ----------
    def grass(s, x, y, h=14, n=5):
        for _ in range(n):
            bx = x + s.j(6)
            lean = s.j(6)
            s.line([(bx, y), (bx + lean * .4, y - h * .55), (bx + lean, y - h * s.r.uniform(.8, 1.2))], w=.8, o=.55, jit=.4, passes=1)

    def stone_face(s, x, y, h=60):
        w = h * .42
        top = y - h
        s.add(f'<path d="M{x - w / 2},{y} C{x - w / 2 - 3},{top + h * .3} {x - w * .38},{top} {x},{top - 2} C{x + w * .38},{top} {x + w / 2 + 3},{top + h * .3} {x + w / 2},{y} Z" fill="#171512" />')
        s.line([(x - w / 2, y), (x - w / 2 - 2, top + h * .35), (x - w * .3, top + 3), (x, top - 2), (x + w * .3, top + 3), (x + w / 2 + 2, top + h * .35), (x + w / 2, y)], w=1.6, o=.9)
        for ex in (-1, 1):
            s.add(f'<ellipse cx="{x + ex * w * .2:.1f}" cy="{top + h * .32:.1f}" rx="{w * .09:.1f}" ry="{h * .05:.1f}" fill="{BG}"/>')
            s.line([(x + ex * w * .2 - w * .12, top + h * .26), (x + ex * w * .2 + w * .1, top + h * .25)], w=1, o=.7, jit=.5, passes=1)
        s.line([(x, top + h * .36), (x - 1, top + h * .5), (x + 2, top + h * .52)], w=1, o=.6, jit=.4, passes=1)
        s.line([(x - w * .2, top + h * .64), (x + w * .2, top + h * .65)], w=1.2, o=.7, jit=.6, passes=1)
        s.hatch(x + w * .18, y - h * .45, w * .26, h * .42, ang=70, gap=4.5, o=.3)
        s.line([(x - w * .7, y + 1), (x + w * .8, y + 2)], w=1.2, o=.5)

    def hut(s, x, y, sz=28, big=False, lit=False, dark_door=True):
        w = sz * (1.5 if big else 1.15)
        h = sz * (1.1 if big else 1.0)
        top = y - h
        s.add(f'<ellipse cx="{x + w * .15}" cy="{y + 2}" rx="{w * .7}" ry="{h * .16}" fill="#000" opacity=".6"/>')
        s.add(f'<path d="M{x - w / 2},{y} Q{x - w * .2},{top + h * .25} {x},{top} Q{x + w * .2},{top + h * .25} {x + w / 2},{y} Q{x},{y + 4} {x - w / 2},{y} Z" fill="#14110e"/>')
        s.line([(x - w / 2, y), (x - w * .22, top + h * .3), (x, top)], w=1.5, o=.9)
        s.line([(x, top), (x + w * .22, top + h * .3), (x + w / 2, y)], w=1.5, o=.9)
        s.curve([(x - w / 2, y), (x, y + 3.5), (x + w / 2, y)], w=1.1, o=.6, passes=1)
        for dx in (-5, -1, 4):  # bone poles through the top
            s.line([(x + dx * .4, top + 4), (x + dx, top - 8 - abs(dx))], w=1.2, o=.8, jit=.5, passes=1)
        s.hatch(x + w * .16, y - h * .4, w * .22, h * .36, ang=62, gap=4, o=.32)
        for k in range(2):  # hide seams
            yy = top + h * (.45 + .2 * k)
            s.line([(x - w * (.25 + .1 * k), yy), (x + w * (.25 + .1 * k), yy + 1)], w=.7, o=.4, jit=.6, passes=1)
        door = f'<path d="M{x - 4.5},{y + 1} Q{x},{y - 13} {x + 4.5},{y + 1} Z" fill="{GLOW if lit else BG}" opacity="{.85 if lit else 1}"/>'
        s.add(door)
        if lit:
            s.glow(x, y - 4, sz * 1.4, .45)

    def palisade(s, cx, cy, rx, ry, gap_at=None):
        n = 120
        for i in range(n):
            a = i / n * 6.283
            x, y = cx + math.cos(a) * rx, cy + math.sin(a) * ry
            if gap_at and math.hypot(x - gap_at[0], y - gap_at[1]) < 34:
                if i % 3 == 0:  # bent stakes, lying inwards
                    ix, iy = x + (cx - x) * .08, y + (cy - y) * .08
                    s.line([(x, y), (ix + s.j(6), iy + s.j(6))], w=1.6, o=.7, passes=1)
                continue
            hgt = 19 + s.j(4)
            s.line([(x, y + 3), (x, y - hgt)], w=2.2, o=.88, jit=.6, passes=1)
            s.line([(x - 1.6, y - hgt + 2), (x, y - hgt - 4), (x + 1.6, y - hgt + 2)], w=1, o=.8, jit=.3, passes=1)
        s.curve([(cx + math.cos(a / 40 * 6.283) * rx, cy + math.sin(a / 40 * 6.283) * ry - 4) for a in range(41)], w=.8, o=.35, passes=1)

    def tracks(s, pts, every=11, size=1.8, c=DIM, o=.75):
        L = 0
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            d = math.hypot(x2 - x1, y2 - y1)
            ang = math.atan2(y2 - y1, x2 - x1)
            k = 0
            while k < d:
                side = 1 if int((L + k) / every) % 2 else -1
                x = x1 + math.cos(ang) * k - math.sin(ang) * side * 2.5
                y = y1 + math.sin(ang) * k + math.cos(ang) * side * 2.5
                s.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{size}" ry="{size * .6}" transform="rotate({math.degrees(ang):.0f} {x:.1f} {y:.1f})" fill="{c}" opacity="{o}"/>')
                k += every
            L += d

    def paw(s, x, y, sc=1.0, rot=0, c=INK, o=.6):
        g = f'<g transform="translate({x} {y}) rotate({rot}) scale({sc})" fill="{c}" opacity="{o}">'
        g += '<ellipse cx="0" cy="3" rx="5" ry="4"/>' + "".join(f'<ellipse cx="{dx}" cy="{dy}" rx="1.7" ry="2.2"/>' for dx, dy in [(-5, -3), (-1.8, -6), (1.8, -6), (5, -3)])
        s.add(g + "</g>")

    def bones(s, x, y, n=4):
        for _ in range(n):
            a = s.r.uniform(0, 3.14)
            L = s.r.uniform(6, 12)
            bx, by = x + s.j(14), y + s.j(9)
            x1, y1, x2, y2 = bx - math.cos(a) * L / 2, by - math.sin(a) * L / 2, bx + math.cos(a) * L / 2, by + math.sin(a) * L / 2
            s.line([(x1, y1), (x2, y2)], w=1.6, o=.75, jit=.3, passes=1)
            for px, py in ((x1, y1), (x2, y2)):
                s.add(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="1.4" fill="{INK}" opacity=".7"/>')

    def skull(s, x, y, sc=1.0):
        s.add(f'<g transform="translate({x} {y}) scale({sc})"><path d="M-6,0 C-7,-9 7,-9 6,0 L4,3 L-4,3 Z" fill="{INK}" opacity=".78"/><circle cx="-2.4" cy="-2" r="1.6" fill="{BG}"/><circle cx="2.4" cy="-2" r="1.6" fill="{BG}"/><path d="M-2,3 v2 M0,3 v2 M2,3 v2" stroke="{BG}" stroke-width=".6"/></g>')

    def blood(s, pts, o=.85):
        for x, y in pts:
            for _ in range(3):
                s.add(f'<circle cx="{x + s.j(3):.1f}" cy="{y + s.j(3):.1f}" r="{s.r.uniform(.6, 1.9):.2f}" fill="{BLOOD}" opacity="{o * s.r.uniform(.5, 1):.2f}"/>')

    def svg(s, extra_defs=""):
        W, H = s.W, s.H
        defs = f'''<defs>
<filter id="rough" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="2.4"/></filter>
<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="8"/><feColorMatrix values="0 0 0 0 .85  0 0 0 0 .8  0 0 0 0 .72  0 0 0 .09 0"/></filter>
<filter id="mottle"><feTurbulence type="fractalNoise" baseFrequency=".008" numOctaves="3" seed="2"/><feColorMatrix values="0 0 0 0 .16  0 0 0 0 .145  0 0 0 0 .12  0 0 0 .4 0"/></filter>
<radialGradient id="glow"><stop offset="0" stop-color="{GLOW}" stop-opacity=".75"/><stop offset=".35" stop-color="{GLOW}" stop-opacity=".22"/><stop offset="1" stop-color="{GLOW}" stop-opacity="0"/></radialGradient>
<radialGradient id="vig" cx=".5" cy=".5" r=".72"><stop offset=".45" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".95"/></radialGradient>
{extra_defs}</defs>'''
        body = "".join(s.el)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="none">{defs}'
                f'<rect width="{W}" height="{H}" fill="{BG}"/><rect width="{W}" height="{H}" filter="url(#mottle)"/>'
                f'{body}<rect width="{W}" height="{H}" filter="url(#grain)"/><rect width="{W}" height="{H}" fill="url(#vig)"/>'
                f'<rect x="6" y="6" width="{W - 12}" height="{H - 12}" fill="none" stroke="{INK}" stroke-width="1.2" opacity=".35"/></svg>')


def route(m):
    p = Pic(m["w"], m["h"], 11)
    P = {n["id"]: (n["x"] * 10, n["y"] * 10) for n in m["nodes"]}
    W, H = p.W, p.H
    # tall frosted grass, upper band
    gx0, gy0 = P["gras"][0], P["gras"][1] - 10
    for _ in range(420):
        a, d = p.r.uniform(0, 6.283), p.r.random() ** .7
        rr = 1 + .25 * math.sin(a * 3 + 1) + .15 * math.sin(a * 7)
        x, y = gx0 + math.cos(a) * 230 * d * rr, gy0 + math.sin(a) * 105 * d * rr
        if math.hypot(x - P["gras"][0], y - P["gras"][1]) < 30 or y < 25: continue
        p.grass(x, y, h=p.r.uniform(10, 24) * (1.2 - d * .5), n=p.r.randint(3, 6))
    # scattered grass elsewhere
    for _ in range(120):
        p.grass(p.r.uniform(20, W - 20), p.r.uniform(40, H - 30), h=p.r.uniform(5, 10), n=3)
    # stone faces in the middle band
    for i, (dx, dy, h) in enumerate([(-110, 14, 58), (-55, -18, 82), (6, 40, 50), (62, -10, 76), (125, 22, 56), (-150, 46, 42), (170, -24, 40)]):
        x, y = P["steine"][0] + dx, P["steine"][1] + dy
        if abs(dx) < 20 and abs(dy) < 20: continue
        p.stone_face(x, y, h)
    # frozen riverbed, lower band
    river = [(-10, 560), (120, 520), (230, 545), (350, 470), (470, 500), (560, 455), (650, 470), (760, 430)]
    p.curve(river, w=1.5, o=.8)
    p.curve([(x, y + 34 + p.j(4)) for x, y in river], w=1.5, o=.8)
    for x, y in river[1:-1]:
        for _ in range(3):
            cx, cy = x + p.j(30), y + 17 + p.j(8)
            p.line([(cx, cy), (cx + p.j(12), cy + p.j(6)), (cx + p.j(18), cy + p.j(10))], w=.7, o=.45, jit=.4, passes=1)
    p.add(f'<ellipse cx="{P["fluss"][0] + 30}" cy="{P["fluss"][1] + 8}" rx="16" ry="5" fill="{INK}" opacity=".18"/>')  # something white under the ice
    # the hollow: concentric contour, fur, small fire
    hx, hy = P["senke"]
    for r in (70, 52, 36):
        p.curve([(hx + math.cos(a / 18 * 6.283) * r * 1.2, hy + math.sin(a / 18 * 6.283) * r * .8) for a in range(19)], w=.8, o=.35, passes=1)
    p.glow(hx + 14, hy - 10, 50, .5)
    p.add(f'<ellipse cx="{hx - 14}" cy="{hy + 12}" rx="11" ry="6" fill="{DIM}" opacity=".55"/>')
    p.blood([(hx + 58, hy - 30), (hx + 64, hy - 40), (hx + 72, hy - 46)], .7)
    p.skull(hx - 40, hy - 46, .9)
    # the last hill: contour rings
    kx, ky = P["huegel"]
    for r in (110, 85, 62, 40):
        p.curve([(kx + math.cos(a / 22 * 6.283) * r * 1.1 + p.j(3), ky + math.sin(a / 22 * 6.283) * r * .75 + p.j(3)) for a in range(23)], w=.8, o=.3 + (110 - r) / 300, passes=1)
    p.hatch(kx + 40, ky + 30, 60, 30, ang=-20, gap=8, o=.2)
    # settlement silhouette: palisade arc and dark huts
    sx, sy = P["siedlung"]
    for i in range(30):
        a = math.radians(115 + i * 4.4)
        x, y = sx + 70 + math.cos(a) * 95, sy + math.sin(a) * 120
        p.line([(x, y + 3), (x, y - 14)], w=2, o=.8, passes=1)
    p.hut(sx + 24, sy - 44, 30); p.hut(sx + 44, sy + 50, 26); p.hut(sx + 70, sy + 4, 24)
    # path of footprints from the hollow
    p.tracks([P["senke"], (P["senke"][0] + 80, P["senke"][1] - 6)], every=10)
    # big paw prints following at a distance
    for i, (x, y) in enumerate([(230, 400), (262, 384), (300, 395), (336, 372)]):
        p.paw(x, y, 1.2, 70, o=.42)
    # compass-ish mark, bones
    p.bones(880, 120, 5)
    p.skull(720, 560, 1.1)
    p.line([(WW := W - 60, 70), (WW, 30)], w=1.2, o=.6)
    p.add(f'<text x="{W - 60}" y="24" text-anchor="middle" fill="{INK}" opacity=".6" font-family="Cardo,serif" font-size="14">N</text>')
    return p.svg()


def village(m):
    p = Pic(m["w"], m["h"], 23)
    P = {n["id"]: (n["x"] * 10, n["y"] * 10) for n in m["nodes"]}
    W, H = p.W, p.H
    cx, cy, rx, ry = W / 2, H / 2 + 4, W / 2 - 34, H / 2 - 30
    # snow mottling, drifting stipple
    p.stipple(cx, cy, rx * 1.1, ry * 1.1, 900, o=.22, rmax=1.1)
    p.palisade(cx, cy, rx, ry, gap_at=P["palisade"])
    # square: ash circle with charred stakes and blankets
    qx, qy = P["platz"]
    p.add(f'<ellipse cx="{qx}" cy="{qy + 4}" rx="78" ry="48" fill="#120f0c"/>')
    p.curve([(qx + math.cos(a / 24 * 6.283) * 78, qy + 4 + math.sin(a / 24 * 6.283) * 48) for a in range(25)], w=1.2, o=.55, passes=2)
    p.stipple(qx, qy + 4, 22, 13, 160, o=.55, rmax=1.4, c="#5a524a")
    for a in range(7):
        ang = a / 7 * 6.283
        p.line([(qx + math.cos(ang) * 6, qy + 4 + math.sin(ang) * 4), (qx + math.cos(ang) * 20, qy + 4 + math.sin(ang) * 12)], w=1.8, o=.6, passes=1)
    for bx, by, rot in [(-38, 14, 20), (34, -14, -30), (30, 20, 60), (-30, -16, -10)]:
        p.add(f'<rect x="{qx + bx - 9}" y="{qy + by - 5}" width="18" height="10" rx="2" transform="rotate({rot} {qx + bx} {qy + by})" fill="{DIM}" opacity=".35"/>')
    p.glow(qx, qy + 4, 30, .18)
    # huts at their places
    lit = {"laterne"}
    for n in m["nodes"]:
        x, y = P[n["id"]]
        i = n["id"]
        if i in ("platz", "tor", "palisade", "brunnen"): continue
        p.hut(x, y - 6, 44 if i not in ("aeltester", "mutterhaus") else 52, big=i in ("aeltester", "laterne"), lit=i in lit)
    # extra unnamed huts for density
    for x, y in [(200, 330), (760, 330), (420, 210), (600, 640), (360, 640), (820, 560), (180, 560), (560, 190)]:
        if min(math.hypot(x - a, y - b) for a, b in P.values()) > 55:
            p.hut(x, y, 30)
    # gate: two tall posts and an open leaf
    gx, gy = P["tor"]
    for dx in (-16, 16):
        p.line([(gx + dx, gy + 4), (gx + dx, gy - 26)], w=3, o=.9, passes=1)
        p.skull(gx + dx, gy - 30, .8)
    p.line([(gx + 16, gy + 2), (gx + 34, gy + 10)], w=2.4, o=.7)
    # tracks out of the gate, many feet
    for k in range(4):
        p.tracks([(gx - 6 + k * 4, gy - 14), (gx - 10 + k * 6, H - 10)], every=12, size=1.5, o=.5)
    # well
    wx, wy = P["brunnen"]
    p.add(f'<ellipse cx="{wx}" cy="{wy}" rx="13" ry="8" fill="{BG}"/>')
    p.curve([(wx + math.cos(a / 14 * 6.283) * 13, wy + math.sin(a / 14 * 6.283) * 8) for a in range(15)], w=2.2, o=.85)
    p.line([(wx - 15, wy - 4), (wx - 15, wy - 22), (wx + 15, wy - 22), (wx + 15, wy - 4)], w=1.6, o=.85)
    p.line([(wx, wy - 22), (wx, wy - 6)], w=.8, o=.6, passes=1)
    # bone carver: bone heap
    bx, by = P["knochen"]
    p.bones(bx + 22, by + 10, 7); p.skull(bx - 24, by + 8, .9)
    # elder: lantern unlit by the door
    ex, ey = P["aeltester"]
    p.add(f'<rect x="{ex + 20}" y="{ey - 10}" width="5" height="8" fill="none" stroke="{INK}" stroke-width="1" opacity=".7"/>')
    # children's house: toys and paws in the snow
    kx, ky = P["kinderhaus"]
    for dx, dy in [(-18, 12), (12, 14), (24, 6)]:
        p.add(f'<circle cx="{kx + dx}" cy="{ky + dy}" r="2" fill="{INK}" opacity=".65"/>')
    for i in range(5):
        p.paw(kx + 40 + i * 13, ky - 26 + i * 9, .7, 120, o=.32)
    # hunters' hut: blood trail to the palisade gap
    jx, jy = P["jaeger"]
    gpx, gpy = P["palisade"]
    p.blood([(jx + (gpx - jx) * t / 9 + p.j(4), jy - 6 + (gpy - jy + 6) * t / 9 + p.j(4)) for t in range(10)])
    # big paw prints through the gap and across the snow
    for t in range(7):
        x = gpx + 14 + t * 22
        y = gpy + 18 + t * 26
        p.paw(x, y, .85, 145, o=.3)
    # storehouse: door pushed in, scattered nuts
    vx, vy = P["vorrat"]
    p.stipple(vx + 24, vy + 6, 10, 5, 22, o=.7, rmax=1.6)
    # lantern house: broken jugs
    lx, ly = P["laterne"]
    for dx in (-28, -20, 24, 31):
        p.add(f'<path d="M{lx + dx - 3},{ly + 2} l2,-6 l3,1 l1,5 z" fill="none" stroke="{INK}" stroke-width=".9" opacity=".6"/>')
    # mother's house: cradle outside? keep a small light line
    mx, my = P["mutterhaus"]
    p.curve([(mx - 20, my + 12), (mx - 14, my + 16), (mx - 8, my + 12)], w=1.2, o=.6, passes=1)
    # bodies in the snow (dark shapes, half covered)
    for x, y, rot in [(300, 470, 20), (690, 380, 70)]:
        p.add(f'<ellipse cx="{x}" cy="{y}" rx="12" ry="5" transform="rotate({rot} {x} {y})" fill="{DIM}" opacity=".4"/>')
        p.stipple(x, y, 14, 8, 30, o=.5)
    # outside: grass and stones in the corners
    for _ in range(90):
        x, y = p.r.uniform(10, W - 10), p.r.uniform(10, H - 10)
        if ((x - cx) / (rx + 30)) ** 2 + ((y - cy) / (ry + 30)) ** 2 > 1:
            p.grass(x, y, h=p.r.uniform(6, 13), n=3)
    p.stone_face(70, H - 40, 46); p.stone_face(W - 70, 120, 38)
    return p.svg()


def glass_shard(p, x, y, sz=14, o=.75):
    pts=[(x+math.cos(a)*sz*p.r.uniform(.4,1),y+math.sin(a)*sz*p.r.uniform(.4,1)*.8) for a in [k*6.283/5+p.j(.3) for k in range(5)]]
    p.add('<path d="M'+" L".join(f"{a:.1f},{b:.1f}" for a,b in pts)+'Z" fill="#1b1916" opacity=".9"/>')
    p.line(pts+[pts[0]], w=1.1, o=o, jit=.4, passes=1)
    p.line([pts[0],(x,y),pts[2]], w=.6, o=o*.6, jit=.3, passes=1)


def feather(p, x, y, h=40, rot=0, glow=False):
    g=f'<g transform="rotate({rot} {x} {y})">'
    p.add(g)
    p.line([(x,y),(x+2,y-h)], w=1.4, o=.9, passes=1)
    for k in range(1,9):
        yy=y-h*k/9
        p.line([(x+1,yy),(x-8+k*.4,yy-6)], w=.7, o=.6, jit=.3, passes=1)
        p.line([(x+1,yy),(x+10-k*.4,yy-6)], w=.7, o=.6, jit=.3, passes=1)
    p.add('</g>')
    if glow: p.glow(x, y-h*.6, h*.9, .35)


def phoenix_route(m):
    p = Pic(m["w"], m["h"], 31)
    P = {n["id"]: (n["x"] * 10, n["y"] * 10) for n in m["nodes"]}
    W, H = p.W, p.H
    # ash lakes (upper band): grey blobs with ripples
    ax, ay = P["asche"]
    for dx, dy, r in [(-90,-20,70),(40,-40,60),(110,10,55),(-20,30,50)]:
        cx, cy = ax+dx, ay+dy
        p.add(f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r*.45}" fill="#2a2622" opacity=".75"/>')
        for k in (1,.7,.45):
            p.curve([(cx+math.cos(a/16*6.283)*r*k, cy+math.sin(a/16*6.283)*r*.45*k) for a in range(17)], w=.7, o=.3, passes=1)
    # glass fields (middle): shards
    gx, gy = P["glas"]
    for _ in range(40):
        x, y = gx+p.r.uniform(-170,170), gy+p.r.uniform(-60,60)
        if math.hypot(x-gx,y-gy) < 28: continue
        glass_shard(p, x, y, p.r.uniform(6,16))
    # bone path (lower): line of bones and skulls
    kx, ky = P["knochen"]
    path=[(P["tor"][0]+40,P["tor"][1]+40),(kx-120,ky+20),(kx,ky+8),(kx+140,ky-10),(P["fuss"][0]-40,P["fuss"][1]+30)]
    p.curve(path, w=.8, o=.35, passes=1)
    for (x1,y1),(x2,y2) in zip(path,path[1:]):
        for t in range(6):
            p.bones(x1+(x2-x1)*t/6, y1+(y2-y1)*t/6, 1)
    p.skull(kx+60, ky+30, 1.0); p.skull(kx-70, ky-26, .8)
    # falling ember feathers across the sky
    for _ in range(14):
        feather(p, p.r.uniform(150, W-80), p.r.uniform(60, H-60), p.r.uniform(18,34), p.r.uniform(-60,60), glow=p.r.random()<.4)
    # settlement at left: lanterns
    tx, ty = P["tor"]
    for dx, dy in [(-20,-30),(10,26),(-34,14)]:
        p.glow(tx+dx, ty+dy, 26, .5)
    p.hut(tx-10, ty-6, 22); p.hut(tx+18, ty+30, 18)
    # glass mountain at right
    mx, my = P["berg"]
    pts=[(mx-150,H-20),(mx-60,my-40),(mx-10,my-170),(mx+30,my-120),(mx+90,my-40),(W+10,H-20)]
    p.add('<path d="M'+" L".join(f"{a},{b}" for a,b in pts)+'Z" fill="#141210"/>')
    p.line(pts, w=1.8, o=.9)
    for _ in range(14):
        x=mx+p.r.uniform(-90,80); y=my+p.r.uniform(-120,140)
        p.line([(x,y),(x+p.j(18),y+p.r.uniform(10,30))], w=.7, o=.45, jit=.4, passes=1)
    p.glow(mx-10, my-165, 60, .6)
    fx_, fy_ = P["fuss"]
    p.stipple(fx_, fy_, 60, 30, 120, o=.35)
    return p.svg()


def phoenix_nest(m):
    p = Pic(m["w"], m["h"], 41)
    P = {n["id"]: (n["x"] * 10, n["y"] * 10) for n in m["nodes"]}
    W, H = p.W, p.H
    # the mountain body: concentric terraces of glass
    cx, cy = W/2, H*.58
    for k, r in enumerate([540, 440, 330, 220, 120]):
        ccy = H*.66 - k*95
        pts=[(cx+math.cos(a/40*6.283)*r*(1+.06*math.sin(a*1.7)), ccy+math.sin(a/40*6.283)*r*.55) for a in range(41)]
        p.add('<path d="M'+" L".join(f"{a:.1f},{b:.1f}" for a,b in pts)+f'Z" fill="#{15+k*2:02x}{13+k*2:02x}{11+k*2:02x}" opacity=".9"/>')
        p.curve(pts, w=1.1, o=.45+k*.08, passes=1)
    for _ in range(70):
        x, y = p.r.uniform(80, W-80), p.r.uniform(80, H-40)
        if min(math.hypot(x-a, y-b) for a, b in P.values()) < 40: continue
        glass_shard(p, x, y, p.r.uniform(5,12), o=.55)
    # nest on the summit
    nx, ny = P["nest"]
    p.glow(nx, ny, 90, .55)
    for k in range(10):
        a=k/10*6.283
        p.line([(nx+math.cos(a)*30, ny+math.sin(a)*12+4),(nx+math.cos(a+.6)*44, ny+math.sin(a+.6)*18+6)], w=1.4, o=.85, passes=1)
    p.add(f'<ellipse cx="{nx}" cy="{ny}" rx="9" ry="12" fill="{INK}" opacity=".85"/>')
    # feather forest
    fx_, fy_ = P["feder"]
    for _ in range(12):
        feather(p, fx_+p.r.uniform(-90,90), fy_+p.r.uniform(-10,50), p.r.uniform(30,55), p.r.uniform(-15,15), glow=p.r.random()<.35)
    # hoard: stacked weapons
    hx, hy = P["hort"]
    for k in range(5):
        p.line([(hx-30+k*12, hy+10),(hx-22+k*12, hy-30)], w=1.6, o=.85, passes=1)
    p.skull(hx+30, hy+8, 1.0); p.bones(hx, hy+20, 4)
    # old camp: four sleeping places in ash
    lx, ly = P["lager"]
    for dx, dy in [(-24,-10),(18,-14),(-14,16),(22,14)]:
        p.add(f'<ellipse cx="{lx+dx}" cy="{ly+dy}" rx="11" ry="5" fill="{DIM}" opacity=".45"/>')
    p.stipple(lx, ly, 10, 6, 40, o=.6, c="#5a524a")
    # hot spring: steaming bowl
    qx, qy = P["quelle"]
    p.add(f'<ellipse cx="{qx}" cy="{qy}" rx="26" ry="11" fill="#0f1a1c" opacity=".9"/>')
    p.curve([(qx+math.cos(a/14*6.283)*26, qy+math.sin(a/14*6.283)*11) for a in range(15)], w=1.4, o=.8)
    for k in range(3):
        p.curve([(qx-10+k*10, qy-8),(qx-14+k*10, qy-22),(qx-6+k*10, qy-34)], w=.8, o=.4, passes=1)
    # cave of years: dark mouth
    hx2, hy2 = P["hoehle"]
    p.add(f'<path d="M{hx2-28},{hy2+12} Q{hx2},{hy2-36} {hx2+28},{hy2+12} Z" fill="{BG}"/>')
    p.curve([(hx2-28,hy2+12),(hx2,hy2-36),(hx2+28,hy2+12)], w=1.8, o=.9)
    p.glow(hx2, hy2, 18, .25)
    # sun stone: notched disc with shadow
    ux, uy = P["uhr"]
    p.add(f'<circle cx="{ux}" cy="{uy}" r="22" fill="#1d1a16"/>')
    p.curve([(ux+math.cos(a/20*6.283)*22, uy+math.sin(a/20*6.283)*22) for a in range(21)], w=1.4, o=.85)
    for k in range(12):
        a=k/12*6.283
        p.line([(ux+math.cos(a)*16, uy+math.sin(a)*16),(ux+math.cos(a)*21, uy+math.sin(a)*21)], w=.7, o=.6, passes=1)
    p.line([(ux,uy),(ux+16,uy-8)], w=2, o=.9, passes=1)
    # mirror wall: tall pane
    sx, sy = P["spiegel"]
    p.add(f'<rect x="{sx-22}" y="{sy-34}" width="44" height="40" fill="#1f2326" opacity=".85"/>')
    p.line([(sx-22,sy+6),(sx-22,sy-34),(sx+22,sy-34),(sx+22,sy+6)], w=1.6, o=.85)
    p.line([(sx-14,sy-26),(sx+6,sy-6)], w=.6, o=.5, passes=1)
    # steps at the ascent
    ax, ay = P["fuss"]
    for k in range(6):
        p.line([(ax-26+k*2, ay-k*9),(ax+26-k*2, ay-k*9)], w=1.1, o=.6, passes=1)
    return p.svg()


if __name__ == "__main__":
    d = json.load(open("/home/claude/kdm-gm/vg/lion.json"))
    A = d["acts"]
    open(f"{OUT}/lion-route.svg", "w").write(route(A[1]["map"]))
    open(f"{OUT}/lion-village.svg", "w").write(village(A[2]["map"]))
    A[1]["map"]["img"] = "maps/lion-route.svg"
    A[2]["map"]["img"] = "maps/lion-village.svg"
    json.dump(d, open("/home/claude/kdm-gm/vg/lion.json", "w"), ensure_ascii=False, indent=1)
    q = json.load(open("/home/claude/kdm-gm/vg/phoenix.json"))
    open(f"{OUT}/phoenix-route.svg", "w").write(phoenix_route(q["acts"][1]["map"]))
    open(f"{OUT}/phoenix-nest.svg", "w").write(phoenix_nest(q["acts"][2]["map"]))
    for f in ("lion-route.svg", "lion-village.svg", "phoenix-route.svg", "phoenix-nest.svg"):
        print(f, os.path.getsize(f"{OUT}/{f}") // 1024, "KB")
