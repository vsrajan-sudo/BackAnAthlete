"""Expressive scribble-and-wash athlete art for Back an Athlete.
Original drawings: dense scribbled masses, etched hatching, loose looping contours and
flowing motion lines in an ink that shifts from red to indigo, over a watercolour wash.
Writes SVG sources and WebP renders.   Usage: python3 tools/gen_expressive.py OUT_DIR"""
import math, os, random, subprocess, sys, tempfile, runpy

_argv = sys.argv[:]
sys.argv = [_argv[0], tempfile.mkdtemp()]
G = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "gen_art.py"), run_name="lib")
sys.argv = _argv
POSES, d = G["POSES"], G["d"]
OUT = sys.argv[1]
SRC = os.path.join(OUT, "src")
os.makedirs(SRC, exist_ok=True)

WASHES = {
    "sunset": ["#F6A53A", "#EF6B2B", "#E2452F", "#C23B5A", "#5468C0", "#2E4AA4"],
    "saffron": ["#FFC24A", "#F7902E", "#EE5A26", "#B8324A", "#3F5BB8"],
    "dusk": ["#F28A3A", "#E1552E", "#9C3A6E", "#4F5FBE", "#2C3F94"],
    "morning": ["#FFD27A", "#F7A23C", "#F06A2E", "#7C8BD6", "#3C57B0"],
}


def f(n):
    return f"{n:.1f}"


class Art:
    def __init__(self, W, H, seed, wash):
        self.W, self.H, self.r = W, H, random.Random(seed)
        self.seed, self.wash = seed, WASHES[wash]
        self.o, self.defs, self.n = [], [], 0
        self.k = W / 560

    def j(self, a):
        return self.r.uniform(-a, a)

    # ---------- primitives
    def path(self, pts, w=1.4, op=.8, jit=2.0, ink="url(#ink)", closed=False):
        q = [(x + self.j(jit), y + self.j(jit)) for x, y in pts]
        if closed:
            q.append(q[0])
        dd = f"M{f(q[0][0])} {f(q[0][1])}"
        for i in range(1, len(q) - 1):
            mx, my = (q[i][0] + q[i + 1][0]) / 2, (q[i][1] + q[i + 1][1]) / 2
            dd += f"Q{f(q[i][0])} {f(q[i][1])} {f(mx)} {f(my)}"
        dd += f"L{f(q[-1][0])} {f(q[-1][1])}"
        self.o.append(f'<path d="{dd}" fill="none" stroke="{ink}" stroke-width="{w*self.k:.2f}" stroke-opacity="{op:.2f}" stroke-linecap="round" stroke-linejoin="round"/>')

    def stroke(self, pts, w=1.8, op=.8, over=.12, jit=2.0):
        a, b = pts[0], pts[-1]
        a2 = (a[0] + (a[0] - pts[1][0]) * over * len(pts) / 3, a[1] + (a[1] - pts[1][1]) * over * len(pts) / 3)
        b2 = (b[0] + (b[0] - pts[-2][0]) * over * len(pts) / 3, b[1] + (b[1] - pts[-2][1]) * over * len(pts) / 3)
        self.path([a2] + pts + [b2], w=w, op=op, jit=jit)

    def arcs(self, cx, cy, rx, ry, n=4, w=1.4, op=.28):
        for _ in range(n):
            a0 = self.r.uniform(0, 6.28); span = self.r.uniform(1.2, 2.6)
            rr = self.r.uniform(.9, 1.25)
            pts = [(cx + math.cos(a0 + t * span / 12) * rx * rr, cy + math.sin(a0 + t * span / 12) * ry * rr) for t in range(13)]
            self.path(pts, w=w, op=op, jit=4)

    def clip(self, polys):
        self.n += 1
        cid = f"c{self.n}"
        shapes = "".join(f'<polygon points="{" ".join(f"{f(x)},{f(y)}" for x, y in p)}"/>' for p in polys)
        self.defs.append(f'<clipPath id="{cid}">{shapes}</clipPath>')
        return cid

    def hatch(self, cid, bbox, ang, gap, w, op, seglen=(30, 90)):
        x0, y0, x1, y1 = bbox
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        R = math.hypot(x1 - x0, y1 - y0) / 2 + 20
        ca, sa = math.cos(ang), math.sin(ang)
        out = []
        k = -R
        while k < R:
            t = -R
            while t < R:
                L = self.r.uniform(*seglen)
                ax, ay = cx - sa * k + ca * t, cy + ca * k + sa * t
                bx, by = ax + ca * L, ay + sa * L
                bend = self.j(L * .12)
                out.append(f"M{f(ax)} {f(ay)}Q{f((ax+bx)/2 - sa*bend)} {f((ay+by)/2 + ca*bend)} {f(bx)} {f(by)}")
                t += L + self.r.uniform(2, 14)
            k += gap + self.j(gap * .35)
        self.o.append(f'<g clip-path="url(#{cid})"><path d="{"".join(out)}" fill="none" stroke="url(#ink)" stroke-width="{w*self.k:.2f}" stroke-opacity="{op}" stroke-linecap="round"/></g>')

    def scribble(self, cid, cx, cy, rx, ry, n=3, steps=90, w=1.8, op=.9):
        g = [f'<g clip-path="url(#{cid})">'] if cid else ["<g>"]
        for _ in range(n):
            x, y = cx + self.j(rx * .5), cy + self.j(ry * .5)
            a = self.r.uniform(0, 6.28)
            pts = []
            for _ in range(steps):
                a += self.j(1.1)
                x += math.cos(a) * rx * .32
                y += math.sin(a) * ry * .32
                # pull back towards centre
                x += (cx - x) * .18
                y += (cy - y) * .18
                pts.append((x, y))
            dd = "M" + "L".join(f"{f(px)} {f(py)}" for px, py in pts)
            g.append(f'<path d="{dd}" fill="none" stroke="url(#ink)" stroke-width="{(w + self.j(.5))*self.k:.2f}" stroke-opacity="{op}" stroke-linejoin="round"/>')
        g.append("</g>")
        self.o.append("".join(g))

    def loops(self, cx, cy, rx, ry, n=7, w=1.4, op=.7):
        for _ in range(n):
            a0 = self.r.uniform(0, 6.28)
            rot = self.j(.3)
            pts = []
            for t in range(26):
                a = a0 + t * .27
                ex, ey = math.cos(a) * (rx + self.j(rx * .1)), math.sin(a) * (ry + self.j(ry * .1))
                pts.append((cx + ex * math.cos(rot) - ey * math.sin(rot), cy + ex * math.sin(rot) + ey * math.cos(rot)))
            self.path(pts, w=w, op=op, jit=1.5)

    def flow(self, sx, sy, dirx, n=14, length=(160, 520), spread=1.0, w=(0.8, 1.8), op=(.18, .5)):
        for _ in range(n):
            L = self.r.uniform(*length)
            a = math.pi if dirx < 0 else 0
            a += self.j(.35 * spread)
            pts = [(sx + self.j(30), sy + self.j(40))]
            x, y = pts[0]
            for i in range(6):
                a += self.j(.22)
                x += math.cos(a) * L / 6
                y += math.sin(a) * L / 6 + i * self.j(6)
                pts.append((x, y))
            ink = "url(#ink)" if self.r.random() > .25 else self.r.choice(self.wash[1:3])
            self.path(pts, w=self.r.uniform(*w) * 1.2, op=self.r.uniform(*op) + .1, jit=3, ink=ink)

    def splats(self, n, cols):
        for _ in range(n):
            x, y, r = self.r.uniform(0, self.W), self.r.uniform(0, self.H), self.r.uniform(3, 14)
            self.o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{self.r.choice(cols)}" fill-opacity="{self.r.uniform(.25,.6):.2f}" filter="url(#bleed)"/>')

    # ---------- background
    def background(self, layout):
        W, H = self.W, self.H
        blobs = []
        for (fx, fy, fr, ci) in layout:
            c = self.wash[ci % len(self.wash)]
            blobs.append(f'<ellipse cx="{f(fx*W)}" cy="{f(fy*H)}" rx="{f(fr*W)}" ry="{f(fr*W*self.r.uniform(.6,.9))}" fill="{c}" fill-opacity="{self.r.uniform(.55,.85):.2f}"/>')
        self.o.append(f'<rect width="{W}" height="{H}" fill="#FBF6EC"/>')
        self.o.append(f'<g filter="url(#wash)">{"".join(blobs)}</g>')
        # soft paper highlights so the drawing can breathe
        self.o.append(f'<ellipse cx="{f(W*.5)}" cy="{f(H*.55)}" rx="{f(W*.28)}" ry="{f(H*.3)}" fill="#FBF6EC" fill-opacity=".38" filter="url(#soft)"/>')

    def svg(self):
        W, H = self.W, self.H
        c = self.wash
        defs = f'''<defs>
<linearGradient id="ink" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{W}" y2="{H}"><stop offset="0" stop-color="#9B2310"/><stop offset=".5" stop-color="#6A1C38"/><stop offset="1" stop-color="#1F2A63"/></linearGradient>
<filter id="wash" x="-30%" y="-30%" width="160%" height="160%"><feTurbulence type="fractalNoise" baseFrequency="0.006" numOctaves="3" seed="{self.seed}" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="{int(W*.18)}" xChannelSelector="R" yChannelSelector="G" result="dm"/><feGaussianBlur in="dm" stdDeviation="{int(W*.035)}"/></filter>
<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{int(W*.06)}"/></filter>
<filter id="bleed" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="2.5"/></filter>
<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="{self.seed}"/><feColorMatrix values="0 0 0 0 0.12  0 0 0 0 0.09  0 0 0 0 0.08  0 0 0 0.10 0"/></filter>
{"".join(self.defs)}</defs>'''
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{defs}'
                + "".join(self.o) + f'<rect width="{W}" height="{H}" filter="url(#grain)"/></svg>')


# ---------- figure
def figure(A, pose, x, y, s, flip=False, props=(), extra=None, dens=1.0, faceflow=True):
    P = dict(POSES[pose]); P.update(extra or {})
    sx = -1 if flip else 1
    W = lambda p: (x + p[0] * s * sx, y + p[1] * s)
    def add(p, v, k=1.0): return (p[0] + v[0] * k, p[1] + v[1] * k)
    hip = (0.0, -44.0); td = d(P["t"]); perp = (-td[1], td[0])
    neck = add(hip, td, 34); waist = add(hip, td, 15); head = add(neck, td, 12)
    shL, shR = add(add(neck, perp, -8), td, -2), add(add(neck, perp, 8), td, -2)
    elL = add(shL, d(P["ls"]), 18); hdL = add(elL, d(P["le"]), 17)
    elR = add(shR, d(P["rs"]), 18); hdR = add(elR, d(P["re"]), 17)
    hpL, hpR = add(hip, perp, -4.5), add(hip, perp, 4.5)
    knL = add(hpL, d(P["lh"]), 22); ftL = add(knL, d(P["lk"]), 22)
    knR = add(hpR, d(P["rh"]), 22); ftR = add(knR, d(P["rk"]), 22)

    def limb(pts, r0, r1):
        Pp = []
        for i in range(len(pts) - 1):
            a, b = pts[i], pts[i + 1]
            for t in range(6):
                Pp.append((a[0] + (b[0] - a[0]) * t / 6, a[1] + (b[1] - a[1]) * t / 6))
        Pp.append(pts[-1])
        L, R = [], []
        for i, p in enumerate(Pp):
            q0, q1 = Pp[max(0, i - 1)], Pp[min(len(Pp) - 1, i + 1)]
            dx, dy = q1[0] - q0[0], q1[1] - q0[1]; ln = math.hypot(dx, dy) or 1
            r = r0 + (r1 - r0) * i / (len(Pp) - 1)
            L.append((p[0] - dy / ln * r, p[1] + dx / ln * r)); R.append((p[0] + dy / ln * r, p[1] - dx / ln * r))
        end = Pp[-1]; ang = math.atan2(Pp[-1][1] - Pp[-2][1], Pp[-1][0] - Pp[-2][0])
        cap = [(end[0] + math.cos(ang + a) * r1 * 1.2, end[1] + math.sin(ang + a) * r1 * 1.2) for a in (-1.2, -.6, 0, .6, 1.2)]
        return [W(p) for p in L + cap[::-1][::-1] + R[::-1]], [W(p) for p in L], [W(p) for p in R]

    prof = [(0, 9.5), (6, 8.6), (13, 7.4), (19, 8.6), (25, 11.2), (30, 11.6), (34, 10.2)]
    sideA = [W(add(add(hip, td, t), perp, wv)) for t, wv in prof]
    sideB = [W(add(add(hip, td, t), perp, -wv)) for t, wv in prof]
    torso = sideA + [W(add(add(hip, td, 36), perp, 0))] + sideB[::-1]
    legB, legBL, legBR = limb([hpL, knL, ftL], 6.2, 3.2)
    armB, armBL, armBR = limb([shL, elL, hdL], 4.6, 2.7)
    legF, legFL, legFR = limb([hpR, knR, ftR], 6.4, 3.3)
    armF, armFL, armFR = limb([shR, elR, hdR], 4.8, 2.8)
    hc = W(head); hr = 9 * s
    headp = [(hc[0] + math.cos(t / 16 * 6.283) * hr, hc[1] + math.sin(t / 16 * 6.283) * hr * 1.08) for t in range(16)]
    body = [torso, legB, armB, legF, armF, headp]
    xs = [p[0] for poly in body for p in poly]; ys = [p[1] for poly in body for p in poly]
    bbox = (min(xs), min(ys), max(xs), max(ys))

    # motion flow behind the athlete
    if faceflow:
        A.flow(*W(hip), -sx, n=int(10 * dens), length=(s * 40, s * 110))
        A.flow(*W(ftL), -sx, n=int(5 * dens), length=(s * 25, s * 70))
    cid = A.clip(body)
    A.hatch(cid, bbox, -0.75 + A.j(.15), gap=s * 1.15, w=1.0, op=.5, seglen=(40, 160))
    cid2 = A.clip([legB, armB, sideB + [W(add(hip, td, 36))] + [W(add(hip, td, t)) for t, _ in prof[::-1]]])
    A.hatch(cid2, bbox, 0.9 + A.j(.15), gap=s * .9, w=1.1, op=.55, seglen=(40, 140))
    hbig = [(hc[0] + (px - hc[0]) * 1.12, hc[1] + (py - hc[1]) * 1.12) for px, py in headp]
    hcid = A.clip([hbig])
    A.scribble(hcid, hc[0], hc[1], hr, hr, n=6, steps=170, w=2.2, op=.95)
    A.scribble(None, hc[0], hc[1], hr * .9, hr * .9, n=1, steps=50, w=1.4, op=.6)
    # loose contours, overshooting
    for poly in (legBL, legBR, armBL, armBR):
        A.stroke(poly, w=1.5, op=.5, jit=s * .5)
    for poly in (legFL, legFR, armFL, armFR):
        for _ in range(2):
            A.stroke(poly, w=2.1, op=.85, jit=s * .45)
    for _ in range(2):
        A.stroke(sideA, w=2.2, op=.85, jit=s * .5)
        A.stroke(sideB, w=2.0, op=.75, jit=s * .5)
    A.arcs(hc[0], hc[1], hr * 1.3, hr * 1.35, n=2, w=1.3, op=.45)
    cx_, cy_ = (bbox[0] + bbox[2]) / 2, (bbox[1] + bbox[3]) / 2
    A.arcs(cx_, cy_, (bbox[2] - bbox[0]) * .62, (bbox[3] - bbox[1]) * .58, n=int(4 * dens), w=1.6, op=.22)

    if "gloves" in props:
        for hnd in (hdL, hdR):
            c = W(hnd); A.scribble(None, c[0], c[1], s * 5, s * 5, n=3, steps=70, w=2.1, op=.95)
    if "ball" in props:
        pass
    if "stick" in props:
        a = W((hdR[0] - 3, hdR[1] - 4)); b = W((hdR[0] + 18, -3)); c = W((hdR[0] + 27, -7))
        for _ in range(3):
            A.path([a, ((a[0]+b[0])/2, (a[1]+b[1])/2), b, c], w=2.4, op=.85, jit=3)
    if "bar" in props:
        a, b = W((hdL[0] - 18, hdL[1])), W((hdR[0] + 18, hdR[1]))
        for _ in range(3):
            A.path([a, ((a[0]+b[0])/2, (a[1]+b[1])/2), b], w=2.6, op=.9, jit=2.5)
        for p in (a, b):
            A.scribble(None, p[0], p[1], s * 3.5, s * 11, n=3, steps=60, w=2.2, op=.95)
    if "bow" in props:
        ad = d(P["re"]); ap = (-ad[1], ad[0]); Hh = hdR
        t1, t2, cp = W(add(Hh, ap, 27)), W(add(Hh, ap, -27)), W(add(Hh, ad, 16))
        for _ in range(3):
            A.path([t1, ((t1[0]+cp[0])/2, (t1[1]+cp[1])/2), cp, ((t2[0]+cp[0])/2, (t2[1]+cp[1])/2), t2], w=2.2, op=.9, jit=3)
        A.path([t1, W(hdL), t2], w=.9, op=.6, jit=1)
        A.path([W(hdL), W(add(Hh, ad, 22))], w=1.6, op=.9, jit=1)
    if "wheelchair" in props:
        c = W(add(hip, (-4, 9)))
        A.loops(c[0], c[1], s * 21, s * 21, n=9, w=1.6, op=.75)
        A.loops(c[0], c[1], s * 3, s * 3, n=3, w=1.4, op=.8)
        fw = W((hip[0] + 44, hip[1] + 25))
        A.path([W((hip[0], hip[1] + 6)), fw], w=2, op=.8, jit=2)
        A.loops(fw[0], fw[1], s * 5, s * 5, n=4, w=1.4, op=.8)
    return {"ftR": W(ftR), "hdR": W(hdR), "head": hc, "hip": W(hip)}


def ground(A, y, x0=None, x1=None):
    x0 = A.W * .05 if x0 is None else x0
    x1 = A.W * .95 if x1 is None else x1
    for _ in range(3):
        A.path([(x0 + A.j(40), y + A.j(4)), ((x0 + x1) / 2, y + A.j(6)), (x1 + A.j(40), y + A.j(4))], w=1.3, op=.35, jit=3)
    for i in range(int((x1 - x0) / 18)):
        xx = x0 + i * 18 + A.j(6)
        A.path([(xx, y + 6), (xx - 14, y + 20)], w=1, op=.28, jit=1)


# ---------- scenes
def render(name, W, H, seed, wash, layout, draw, title):
    A = Art(W, H, seed, wash)
    A.background(layout)
    draw(A, W, H)
    A.splats(14, A.wash)
    svgp = os.path.join(SRC, name + ".svg")
    open(svgp, "w").write(A.svg())
    png = os.path.join(SRC, name + ".png")
    subprocess.run(["rsvg-convert", "-w", str(W), svgp, "-o", png], check=True)
    subprocess.run(["convert", png, "-quality", "80", os.path.join(OUT, name + ".webp")], check=True)
    os.remove(png)
    return title


LAY_A = [(.15, .15, .35, 0), (.55, .1, .3, 1), (.9, .3, .3, 2), (.2, .75, .3, 4), (.7, .9, .35, 5), (.5, .5, .2, 3)]
LAY_B = [(.85, .15, .35, 0), (.4, .1, .3, 1), (.1, .4, .3, 2), (.8, .8, .35, 4), (.3, .95, .35, 5), (.55, .45, .2, 3)]
LAY_C = [(.5, .05, .4, 0), (.1, .3, .3, 2), (.95, .45, .3, 1), (.5, 1.0, .45, 4), (.2, .9, .25, 3)]

SCENES = []


def scene(name, seed, wash, lay, title, W=1200, H=900):
    def deco(fn):
        SCENES.append((name, W, H, seed, wash, lay, fn, title))
        return fn
    return deco


@scene("ex-sprint", 11, "sunset", LAY_A, "Two sprinters driving towards the line", 1200, 1350)
def _(A, W, H):
    ground(A, H * .9)
    figure(A, "sprint", W * .3, H * .9, 7.2)
    figure(A, "sprint", W * .68, H * .86, 8.2)
    A.path([(W * .9, H * .9), (W * .9, H * .2)], w=1.6, op=.5, jit=4)


@scene("ex-wrestling", 12, "dusk", LAY_B, "Two wrestlers locked together")
def _(A, W, H):
    ground(A, H * .92)
    figure(A, "wrestle", W * .38, H * .92, 7.4, faceflow=False)
    figure(A, "wrestle", W * .63, H * .92, 7.4, True, faceflow=False)
    A.loops(W * .5, H * .45, W * .34, H * .38, n=4, w=1.1, op=.3)


@scene("ex-boxing", 13, "sunset", LAY_C, "Two boxers mid-bout")
def _(A, W, H):
    ground(A, H * .93)
    figure(A, "punch", W * .3, H * .93, 7.8, props=("gloves",))
    figure(A, "guard", W * .76, H * .93, 7.4, True, props=("gloves",), faceflow=False)


@scene("ex-hockey", 14, "morning", LAY_A, "A hockey player driving the ball")
def _(A, W, H):
    ground(A, H * .92)
    figure(A, "hockey", W * .4, H * .92, 8.2, props=("stick",))
    A.loops(W * .8, H * .9, 18, 18, n=6, w=1.6, op=.9)
    A.flow(W * .78, H * .89, -1, n=6, length=(80, 220), spread=.4)


@scene("ex-archery", 15, "saffron", LAY_B, "An archer drawing the bow at full stretch")
def _(A, W, H):
    ground(A, H * .92)
    figure(A, "archer", W * .32, H * .92, 8.2, props=("bow",), faceflow=False)
    for r in (110, 70, 32):
        A.loops(W * .84, H * .3, r, r, n=3, w=1.4, op=.7)
    A.scribble(None, W * .84, H * .3, 18, 18, n=3, steps=60, w=2.2, op=.95)
    A.flow(W * .55, H * .32, 1, n=5, length=(120, 260), spread=.2, op=(.2, .4))


@scene("ex-para", 16, "dusk", LAY_C, "A wheelchair racer at full speed")
def _(A, W, H):
    ground(A, H * .93)
    figure(A, "seated", W * .5, H * .84, 6.0, props=("wheelchair",))
    A.flow(W * .3, H * .7, -1, n=14, length=(150, 420))


@scene("ex-lifting", 17, "sunset", LAY_B, "A weightlifter holding the bar overhead")
def _(A, W, H):
    ground(A, H * .94)
    figure(A, "lift", W * .5, H * .94, 5.6, props=("bar",), faceflow=False)
    A.loops(W * .5, H * .2, W * .3, H * .08, n=4, w=1.1, op=.3)


@scene("ex-football", 18, "morning", LAY_C, "A footballer striking the ball")
def _(A, W, H):
    ground(A, H * .93)
    figure(A, "kick", W * .38, H * .93, 7.8)
    A.loops(W * .8, H * .45, 38, 38, n=9, w=1.6, op=.85)
    A.scribble(None, W * .8, H * .45, 30, 30, n=2, steps=60, w=1.4, op=.6)
    A.flow(W * .76, H * .47, -1, n=8, length=(100, 260), spread=.5)


@scene("ex-kabaddi", 19, "saffron", LAY_A, "A kabaddi raider reaching for the touch")
def _(A, W, H):
    ground(A, H * .93)
    figure(A, "raid", W * .36, H * .93, 7.8)
    figure(A, "defend", W * .78, H * .93, 6.2, True, faceflow=False)
    A.path([(W * .58, H * .93), (W * .58, H * .35)], w=1.4, op=.4, jit=6)


@scene("ex-coach", 20, "dusk", LAY_B, "A boxer training with her coach")
def _(A, W, H):
    ground(A, H * .93)
    figure(A, "guard", W * .34, H * .93, 7.6, props=("gloves",), faceflow=False)
    figure(A, "coach", W * .74, H * .93, 7.2, True, faceflow=False)


@scene("ex-athletics", 21, "saffron", LAY_C, "A sprinter mid-stride")
def _(A, W, H):
    ground(A, H * .92)
    figure(A, "sprint", W * .54, H * .9, 8.4)


if __name__ == "__main__":
    only = set(sys.argv[2:])
    for sc in SCENES:
        if not only or sc[0] in only:
            render(*sc)
            print("rendered", sc[0])


def texture(name, W, H, seed, wash, lay, flows):
    A = Art(W, H, seed, wash)
    A.background(lay)
    for (x, y, dx, n) in flows:
        A.flow(W * x, H * y, dx, n=n, length=(W * .2, W * .6), op=(.12, .3), w=(.6, 1.2))
    A.splats(10, A.wash)
    svgp = os.path.join(SRC, name + ".svg")
    open(svgp, "w").write(A.svg())
    png = os.path.join(SRC, name + ".png")
    subprocess.run(["rsvg-convert", "-w", str(W), svgp, "-o", png], check=True)
    subprocess.run(["convert", png, "-quality", "78", os.path.join(OUT, name + ".webp")], check=True)
    os.remove(png)


if __name__ == "__main__" and (not sys.argv[2:] or "textures" in sys.argv[2:]):
    texture("wash-hero", 1600, 1000, 31, "sunset", [(.05, .1, .3, 0), (.35, .0, .25, 1), (.95, .15, .32, 2), (.7, .55, .2, 3), (.15, .95, .3, 4), (.85, 1.0, .35, 5)], [(.9, .3, -1, 10), (.1, .8, 1, 8)])
    texture("wash-band", 1600, 600, 32, "dusk", [(.1, .3, .3, 0), (.45, .7, .3, 1), (.8, .2, .3, 3), (1.0, .9, .3, 4)], [(.95, .5, -1, 8)])
    print("textures")
