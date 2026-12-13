"""Chaotic pen-scribble athlete drawings for Back an Athlete.
Each figure is built from a light/shadow density map; thousands of wandering pen
lines tangle where the map is dark and fray out where it is light, so the athlete
emerges from the chaos. Original artwork.   Usage: python3 tools/gen_scribble.py OUT [names...]"""
import math, os, random, subprocess, sys, tempfile, runpy
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

_argv = sys.argv[:]
sys.argv = [_argv[0], tempfile.mkdtemp()]
G = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "gen_art.py"), run_name="lib")
sys.argv = _argv
POSES, d = G["POSES"], G["d"]
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

INK, PAPER, ACC = "#141519", "#FBF8F2", "#FF5A1F"


def f(n):
    return f"{n:.1f}"


def add(p, v, k=1.0):
    return (p[0] + v[0] * k, p[1] + v[1] * k)


def body(pose, x, y, s, flip=False, extra=None):
    """World-space parts of one athlete: list of (polygon, darkness) plus key joints."""
    P = dict(POSES[pose]); P.update(extra or {})
    sx = -1 if flip else 1
    W = lambda p: (x + p[0] * s * sx, y + p[1] * s)
    hip = (0.0, -44.0); td = d(P["t"]); perp = (-td[1], td[0])
    neck = add(hip, td, 34); head = add(neck, td, 12)
    shL, shR = add(add(neck, perp, -8.5), td, -2.5), add(add(neck, perp, 8.5), td, -2.5)
    elL = add(shL, d(P["ls"]), 18); hdL = add(elL, d(P["le"]), 17)
    elR = add(shR, d(P["rs"]), 18); hdR = add(elR, d(P["re"]), 17)
    hpL, hpR = add(hip, perp, -4.5), add(hip, perp, 4.5)
    knL = add(hpL, d(P["lh"]), 22); ftL = add(knL, d(P["lk"]), 22)
    knR = add(hpR, d(P["rh"]), 22); ftR = add(knR, d(P["rk"]), 22)

    def limb(pts, rs):
        Pp, R = [], []
        for i in range(len(pts) - 1):
            a, b = pts[i], pts[i + 1]
            for t in range(8):
                Pp.append((a[0] + (b[0] - a[0]) * t / 8, a[1] + (b[1] - a[1]) * t / 8))
                R.append(rs[i] + (rs[i + 1] - rs[i]) * t / 8)
        Pp.append(pts[-1]); R.append(rs[-1])
        L, Rt = [], []
        for i, p in enumerate(Pp):
            q0, q1 = Pp[max(0, i - 1)], Pp[min(len(Pp) - 1, i + 1)]
            dx, dy = q1[0] - q0[0], q1[1] - q0[1]; ln = math.hypot(dx, dy) or 1
            L.append((p[0] - dy / ln * R[i], p[1] + dx / ln * R[i])); Rt.append((p[0] + dy / ln * R[i], p[1] - dx / ln * R[i]))
        return [W(p) for p in L + Rt[::-1]]

    def foot(kn, ft):
        dx, dy = ft[0] - kn[0], ft[1] - kn[1]; ln = math.hypot(dx, dy) or 1
        fwd = (1, 0) if dy > 0 else (dx / ln, dy / ln)
        return [W(p) for p in (add(ft, (0, -2.5)), add(add(ft, fwd, 8), (0, -1.5)), add(add(ft, fwd, 8), (0, 1.5)), add(ft, (-2, 2)))]

    prof = [(0, 10), (7, 9), (14, 8), (21, 9.5), (27, 11.5), (32, 11.5), (35, 9)]
    A = [add(add(hip, td, t), perp, w) for t, w in prof]; B = [add(add(hip, td, t), perp, -w) for t, w in prof]
    torso = [W(p) for p in A + B[::-1]]
    shade = [W(p) for p in [add(add(hip, td, t), perp, -w) for t, w in prof] + [add(hip, td, t) for t, _ in prof[::-1]]]
    hc = W(head); hr = 8.5 * s
    headp = [(hc[0] + math.cos(t / 20 * 6.283) * hr * .92, hc[1] + math.sin(t / 20 * 6.283) * hr * 1.05) for t in range(20)]
    face = [(hc[0] + math.cos(t / 12 * 6.283) * hr * .45 + sx * hr * .25, hc[1] + math.sin(t / 12 * 6.283) * hr * .3 + hr * .05) for t in range(12)]
    parts = [
        (limb([hpL, knL, ftL], [8.6, 6.4, 3.8]), .56), (limb([shL, elL, hdL], [6.0, 4.6, 3.4]), .54),
        (torso, .36), (shade, .28),
        (limb([hpR, knR, ftR], [8.8, 6.6, 4.0]), .46), (limb([shR, elR, hdR], [6.2, 4.8, 3.6]), .46),
        (foot(knL, ftL), .75), (foot(knR, ftR), .7),
        (headp, .42), (face, -.2),
        (limb([neck, add(neck, td, 5)], [4.5, 4.5]), .45),
    ]
    ad = d(P["re"]); ap = (-ad[1], ad[0])
    bow = [add(add(hdR, ap, 27 * math.cos(t)), ad, 15 * math.sin(abs(t) * 0 + (math.pi / 2 - abs(t)))) for t in [i / 8 * 1.4 - .7 for i in range(9)]]
    J = {k: W(v) for k, v in dict(hip=hip, neck=neck, head=head, hdL=hdL, hdR=hdR, ftL=ftL, ftR=ftR, knL=knL, knR=knR, elR=elR, elL=elL,
                                   bowA=add(hdR, ap, 27), bowB=add(hdR, ap, -27), arrow=add(hdR, ad, 24)).items()}
    J["bow"] = [W(add(add(hdR, ap, 27 * math.sin(t)), ad, 13 * math.cos(t))) for t in [i / 10 * math.pi - math.pi / 2 for i in range(11)]]
    chains = [[W(p) for p in c] for c in ([hpL, knL, ftL], [hpR, knR, ftR], [shL, elL, hdL], [shR, elR, hdR], [hip, neck])]
    return parts, J, chains, (hc, hr), P, s, sx


class Pen:
    def __init__(self, W, H, seed):
        self.W, self.H, self.r = W, H, random.Random(seed)
        self.np = np.random.default_rng(seed)
        self.dens = Image.new("F", (W, H), 0.0)
        self.paths, self.extra = [], []
        self.k = W / 1200
        self.cap = .82

    def paint(self, polys, val, blur):
        layer = Image.new("L", (self.W, self.H), 0)
        dr = ImageDraw.Draw(layer)
        for p in polys:
            dr.polygon([(int(a), int(b)) for a, b in p], fill=int(255 * abs(val)))
        layer = layer.filter(ImageFilter.GaussianBlur(blur))
        sign = -1 if val < 0 else 1
        a = np.asarray(self.dens) + sign * np.asarray(layer, dtype=np.float32) / 255.0
        self.dens = Image.fromarray(np.clip(a, 0, self.cap).astype(np.float32), "F")

    def blob(self, cx, cy, rx, ry, val, blur=6):
        self.paint([[(cx + math.cos(t / 24 * 6.283) * rx, cy + math.sin(t / 24 * 6.283) * ry) for t in range(24)]], val, blur)

    def scribble(self, n_walks, step=(3.5, 8.0), maxlen=300, turn=0.38, keep=1.45, wid=(0.5, 1.15), op=(.35, .8), floor=.02):
        D = np.asarray(self.dens)
        flat = np.clip(D, 0, None).ravel() ** 1.05
        prob = flat / flat.sum()
        starts = self.np.choice(flat.size, size=n_walks, p=prob)
        H, W = D.shape
        for st in starts:
            y, x = divmod(int(st), W)
            x += self.r.random(); y += self.r.random()
            a = self.r.uniform(0, 6.283)
            curl = self.r.choice((-1, 1)) * self.r.uniform(.12, .5)
            pts = [(x, y)]
            st_len = self.r.uniform(*step) * self.k
            for _ in range(maxlen):
                a += self.r.gauss(curl, turn)
                if self.r.random() < .04:
                    curl = -curl
                x += math.cos(a) * st_len; y += math.sin(a) * st_len
                if not (0 <= x < W and 0 <= y < H):
                    break
                dv = D[int(y), int(x)]
                pts.append((x, y))
                if self.r.random() > min(.93, dv * keep + floor):
                    break
            if len(pts) > 3:
                self.paths.append((pts, self.r.uniform(*wid) * self.k, self.r.uniform(*op)))

    def line(self, pts, w=1.1, op=.7, jit=3, col=INK):
        q = [(x + self.r.uniform(-jit, jit), y + self.r.uniform(-jit, jit)) for x, y in pts]
        self.extra.append((q, w * self.k, op, col))

    def gesture(self, chain, n=3, jit=8, over=.25, w=1.0, op=.6):
        for _ in range(n):
            a, b = chain[0], chain[-1]
            ext0 = (a[0] + (a[0] - chain[1][0]) * over, a[1] + (a[1] - chain[1][1]) * over)
            ext1 = (b[0] + (b[0] - chain[-2][0]) * over, b[1] + (b[1] - chain[-2][1]) * over)
            pts = [ext0] + chain + [ext1]
            fine = []
            for i in range(len(pts) - 1):
                for t in range(5):
                    fine.append((pts[i][0] + (pts[i + 1][0] - pts[i][0]) * t / 5, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * t / 5))
            fine.append(pts[-1])
            self.line(fine, w=w, op=op, jit=jit * self.k)

    def arc(self, cx, cy, rx, ry, a0, span, w=1.0, op=.5, col=INK, n=1):
        for _ in range(n):
            rr = self.r.uniform(.92, 1.08)
            pts = [(cx + math.cos(a0 + span * t / 30) * rx * rr, cy + math.sin(a0 + span * t / 30) * ry * rr) for t in range(31)]
            self.line(pts, w=w, op=op, jit=2 * self.k, col=col)

    def ball(self, cx, cy, r, n=60):
        for _ in range(n):
            a = self.r.uniform(0, 6.283); rot = self.r.uniform(0, 3.14)
            ex, ey = r * self.r.uniform(.15, 1.0), r * self.r.uniform(.15, 1.0)
            ocx, ocy = cx, cy
            cx, cy = ocx + self.r.uniform(-.35, .35) * r, ocy + self.r.uniform(-.35, .35) * r
            pts = []
            for t in range(18):
                b = a + t * .38
                px, py = math.cos(b) * ex, math.sin(b) * ey
                pts.append((cx + px * math.cos(rot) - py * math.sin(rot), cy + px * math.sin(rot) + py * math.cos(rot)))
            self.line(pts, w=self.r.uniform(.6, 1.3), op=self.r.uniform(.55, .9), jit=1.2 * self.k)
            cx, cy = ocx, ocy

    def ground(self, x0, x1, y, h=26, val=.5):
        self.paint([[(x0, y - h * .3), (x1, y - h * .3), (x1 - 40, y + h * .7), (x0 + 40, y + h * .7)]], val, 10)

    def svg(self):
        def dpath(pts):
            s = f"M{f(pts[0][0])} {f(pts[0][1])}"
            for i in range(1, len(pts) - 1):
                mx, my = (pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2
                s += f"Q{f(pts[i][0])} {f(pts[i][1])} {f(mx)} {f(my)}"
            return s
        out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.W} {self.H}" width="{self.W}" height="{self.H}">',
               f'<rect width="{self.W}" height="{self.H}" fill="{PAPER}"/>']
        for pts, w, op, col in self.extra:
            out.append(f'<path d="{dpath(pts)}" fill="none" stroke="{col}" stroke-width="{w:.2f}" stroke-opacity="{op:.2f}" stroke-linecap="round"/>')
        for pts, w, op in self.paths:
            out.append(f'<path d="{dpath(pts)}" fill="none" stroke="{INK}" stroke-width="{w:.2f}" stroke-opacity="{op:.2f}" stroke-linecap="round" stroke-linejoin="round"/>')
        out.append("</svg>")
        return "".join(out)


def athlete(pen, pose, x, y, s, flip=False, props=(), extra=None, walks=3600, motion=True):
    parts, J, chains, (hc, hr), P, s_, sx = body(pose, x, y, s, flip, extra)
    for poly, val in parts:
        pen.paint([poly], val, blur=s * 1.1)
    pen.blob(hc[0], hc[1] - hr * .4, hr * .85, hr * .45, .45, blur=s * 1.2)  # hair mass
    for jn in ("knL", "knR", "elR", "elL"):
        pen.blob(J[jn][0], J[jn][1], s * 4.5, s * 4.5, .15, blur=s * 1.5)
    for c in chains:
        pen.gesture(c, n=3, jit=s * 1.4, w=1.0, op=.6)
    if motion:
        bx = J["hip"][0]; by = J["hip"][1]
        for i in range(2):
            pen.arc(bx - sx * s * 6, by - s * 14, s * (42 + i * 9), s * (48 + i * 8), (math.pi * .55 if sx > 0 else -math.pi * .55) + pen.r.uniform(-.3, .3), sx * pen.r.uniform(.8, 1.6), w=pen.r.uniform(.6, 1.2), op=.3, n=2)
    if "gloves" in props:
        for h in (J["hdL"], J["hdR"]):
            pen.blob(h[0], h[1], s * 5.2, s * 4.8, .7, blur=s)
    if "stick" in props:
        h = J["hdR"]
        pen.gesture([(h[0], h[1]), (h[0] + sx * s * 21, y - s * 3), (h[0] + sx * s * 29, y - s * 7)], n=4, jit=s * .5, over=.05, w=1.6, op=.85)
    if "bar" in props:
        a, b = J["hdL"], J["hdR"]
        a2, b2 = (a[0] - sx * s * 18, a[1]), (b[0] + sx * s * 18, b[1])
        pen.gesture([a2, ((a2[0] + b2[0]) / 2, (a2[1] + b2[1]) / 2), b2], n=4, jit=s * .4, over=.02, w=1.8, op=.9)
        for p in (a2, b2):
            pen.paint([[(p[0] - s * 3.5, p[1] - s * 11), (p[0] + s * 3.5, p[1] - s * 11), (p[0] + s * 3.5, p[1] + s * 11), (p[0] - s * 3.5, p[1] + s * 11)]], .95, s)
    if "bow" in props:
        for _ in range(4):
            pen.line(J["bow"], w=1.5, op=.85, jit=s * .5)
        pen.line([J["bow"][0], J["hdL"], J["bow"][-1]], w=.7, op=.6, jit=1)
        pen.line([J["hdL"], J["arrow"]], w=1.3, op=.9, jit=1)
    if "wheelchair" in props:
        hp = J["hip"]
        cx, cy = hp[0] - sx * s * 4, hp[1] + s * 9
        for _ in range(14):
            pen.arc(cx, cy, s * 21, s * 21, pen.r.uniform(0, 6.28), pen.r.uniform(2.5, 6.28), w=1.1, op=.7)
        pen.blob(cx, cy, s * 3, s * 3, .9, blur=s * .6)
        fw = (hp[0] + sx * s * 44, hp[1] + s * 25)
        pen.gesture([(hp[0], hp[1] + s * 6), fw], n=3, jit=s * .6, over=.02, w=1.3, op=.8)
        pen.ball(fw[0], fw[1], s * 5, n=14)
    pen.scribble(walks)
    # loose halo: long faint loops that wander around the figure
    core = pen.dens
    arr = np.asarray(core)
    L = Image.fromarray(np.uint8(np.clip(arr, 0, 1) * 255), "L").filter(ImageFilter.GaussianBlur(s * 5))
    pen.dens = Image.fromarray(np.asarray(L, dtype=np.float32) / 255.0, "F")
    pen.scribble(int(walks * .09), step=(5, 11), maxlen=180, turn=.3, keep=1.6, wid=(.4, .9), op=(.18, .45), floor=.05)
    pen.dens = Image.new("F", (pen.W, pen.H), 0.0)  # next figure starts from a clean map
    return J


def render(name, W, H, seed, draw):
    pen = Pen(W, H, seed)
    draw(pen, W, H)
    pen.scribble(0) if False else None
    tmp = tempfile.mkdtemp()
    svgp, png = os.path.join(tmp, name + ".svg"), os.path.join(tmp, name + ".png")
    open(svgp, "w").write(pen.svg())
    subprocess.run(["rsvg-convert", "-w", str(W), svgp, "-o", png], check=True)
    subprocess.run(["convert", png, "-quality", "82", os.path.join(OUT, name + ".webp")], check=True)


def ground_line(pen, x0, x1, y, walks=260):
    pen.ground(x0, x1, y, h=pen.H * .03, val=.45)
    pen.scribble(walks, maxlen=60, turn=.35)
    pen.dens = Image.new("F", (pen.W, pen.H), 0.0)


SCENES = []


def scene(name, seed, W=1200, H=900):
    def deco(fn):
        SCENES.append((name, W, H, seed, fn)); return fn
    return deco


@scene("ex-football", 41)
def _(p, W, H):
    ground_line(p, W * .12, W * .92, H * .93)
    J = athlete(p, "kick", W * .4, H * .93, 6.6)
    p.ball(W * .78, H * .86, 46, n=90)
    for i in range(3):
        p.arc(W * .55, H * .6, W * .3, H * .5, -1.9 + i * .05, 1.3, w=1.0, op=.4)
    p.arc(W * .55, H * .6, W * .32, H * .52, -1.9, 1.0, w=2.2, op=.75, col=ACC)


@scene("ex-sprint", 42, 1200, 1350)
def _(p, W, H):
    ground_line(p, W * .05, W * .95, H * .9)
    athlete(p, "sprint", W * .3, H * .9, 6.2, walks=1300)
    athlete(p, "sprint", W * .66, H * .87, 7.2)
    p.arc(W * .5, H * .55, W * .5, H * .35, 2.2, 1.4, w=2.2, op=.75, col=ACC)


@scene("ex-athletics", 43)
def _(p, W, H):
    ground_line(p, W * .1, W * .9, H * .92)
    athlete(p, "sprint", W * .52, H * .9, 7.4)
    p.arc(W * .52, H * .5, W * .36, H * .4, 2.0, 1.5, w=2.2, op=.75, col=ACC)


@scene("ex-wrestling", 44)
def _(p, W, H):
    ground_line(p, W * .1, W * .9, H * .93)
    athlete(p, "wrestle", W * .34, H * .93, 6.4, motion=False, extra=dict(t=140, rs=95, re=60))
    athlete(p, "wrestle", W * .68, H * .93, 6.0, True, motion=False, extra=dict(t=125, ls=60, le=20, lh=-30, rh=45), walks=3000)
    p.arc(W * .5, H * .5, W * .4, H * .42, 3.6, 2.2, w=2.2, op=.7, col=ACC)


@scene("ex-boxing", 45)
def _(p, W, H):
    ground_line(p, W * .1, W * .9, H * .93)
    athlete(p, "punch", W * .3, H * .93, 6.8, props=("gloves",))
    athlete(p, "guard", W * .76, H * .93, 6.4, True, props=("gloves",), motion=False)
    p.arc(W * .5, H * .38, W * .3, H * .2, 3.4, 2.4, w=2.2, op=.7, col=ACC)


@scene("ex-hockey", 46)
def _(p, W, H):
    ground_line(p, W * .08, W * .92, H * .92)
    athlete(p, "hockey", W * .4, H * .92, 7.2, props=("stick",))
    p.ball(W * .8, H * .9, 16, n=40)
    p.arc(W * .5, H * .62, W * .42, H * .3, 2.4, 1.6, w=2.2, op=.7, col=ACC)


@scene("ex-archery", 47)
def _(p, W, H):
    ground_line(p, W * .08, W * .92, H * .92)
    athlete(p, "archer", W * .3, H * .92, 7.2, props=("bow",), motion=False)
    for r in (95, 60, 26):
        for _ in range(3):
            p.arc(W * .84, H * .3, r, r, p.r.uniform(0, 6.28), 6.0, w=1.1, op=.7)
    p.ball(W * .84, H * .3, 14, n=30)
    p.arc(W * .84, H * .3, 120, 120, 3.6, 2.2, w=2.2, op=.75, col=ACC)


@scene("ex-para", 48)
def _(p, W, H):
    ground_line(p, W * .08, W * .92, H * .93)
    athlete(p, "seated", W * .5, H * .84, 5.8, props=("wheelchair",))
    p.arc(W * .5, H * .6, W * .42, H * .34, 2.3, 1.7, w=2.2, op=.75, col=ACC)


@scene("ex-lifting", 49)
def _(p, W, H):
    ground_line(p, W * .12, W * .88, H * .94)
    athlete(p, "lift", W * .5, H * .94, 5.4, props=("bar",), motion=False)
    p.arc(W * .5, H * .55, W * .36, H * .44, 3.6, 2.2, w=2.2, op=.7, col=ACC)


@scene("ex-kabaddi", 50)
def _(p, W, H):
    ground_line(p, W * .06, W * .94, H * .93)
    athlete(p, "raid", W * .36, H * .93, 6.8)
    athlete(p, "defend", W * .8, H * .93, 5.4, True, motion=False, walks=1200)
    p.line([(W * .6, H * .93), (W * .6, H * .4)], w=1.2, op=.5, jit=4)
    p.arc(W * .4, H * .55, W * .34, H * .36, 2.3, 1.6, w=2.2, op=.7, col=ACC)


@scene("ex-coach", 51)
def _(p, W, H):
    ground_line(p, W * .08, W * .92, H * .93)
    athlete(p, "guard", W * .34, H * .93, 6.6, props=("gloves",), motion=False)
    athlete(p, "coach", W * .74, H * .93, 6.2, True, motion=False, walks=1300)
    p.arc(W * .5, H * .5, W * .44, H * .4, 3.5, 2.2, w=2.2, op=.7, col=ACC)


# ---- first-phase Olympic individual sports (Dec 2026) ----
def seg(p, a, b, n=3, w=1.4, op=.85, jit=1.5):
    """A straight hand-drawn stroke from a to b (pen.line needs several points to show)."""
    pts = [(a[0] + (b[0] - a[0]) * t / 12, a[1] + (b[1] - a[1]) * t / 12) for t in range(13)]
    for _ in range(n):
        p.line(pts, w=w, op=op, jit=jit)


@scene("ex-swimming", 52)
def _(p, W, H):
    J = athlete(p, "stand", W * .44, H * .5 + 44 * 6.4, 6.4, motion=False,
                extra=dict(t=92, ls=94, le=98, rs=206, re=168, lh=-84, lk=-92, rh=-96, rk=-88))
    for i in range(7):  # water
        y = H * (.47 + i * .065)
        pts = [(W * .04 + k * W * .046, y + math.sin(k * .9 + i) * 9) for k in range(21)]
        p.line(pts, w=1.1, op=.45 - i * .04, jit=2)
    for k in range(3):
        p.arc(W * .86, H * .46, 40 + k * 16, 18 + k * 6, 3.4, 2.8, w=1.0, op=.5)
    p.arc(W * .46, H * .44, W * .42, H * .1, 3.4, 2.6, w=2.2, op=.75, col=ACC)


@scene("ex-badminton", 53)
def _(p, W, H):
    ground_line(p, W * .12, W * .88, H * .94)
    J = athlete(p, "stand", W * .42, H * .94, 5.4,
                extra=dict(t=172, ls=132, le=158, rs=196, re=162, lh=-30, lk=-14, rh=36, rk=20))
    h = J["hdR"]; top = (h[0] + W * .01, h[1] - H * .1)
    seg(p, h, top, w=1.8)
    for _ in range(5):
        p.arc(top[0], top[1] - 30, 24, 34, p.r.uniform(0, 6.28), 6.1, w=1.1, op=.8)
    sx, sy = W * .74, H * .2  # shuttle
    p.ball(sx, sy, 9, n=20)
    for k in range(5):
        seg(p, (sx, sy), (sx + 30 + k * 4, sy - 22 + k * 11), n=1, w=.9, op=.7, jit=.6)
    p.arc(W * .6, H * .3, W * .2, H * .16, 3.2, 2.0, w=2.2, op=.75, col=ACC)


@scene("ex-shooting", 54)
def _(p, W, H):
    ground_line(p, W * .1, W * .9, H * .94)
    J = athlete(p, "stand", W * .36, H * .92, 6.9, motion=False,
                extra=dict(t=186, ls=70, le=128, rs=100, re=74, lh=-14, lk=-6, rh=14, rk=6))
    sh = J["hdL"]
    a, b = (J["hdR"][0] - 40, J["hdR"][1] - 6), (sh[0] + W * .26, sh[1] - 10)
    seg(p, a, b, n=4, w=2.2, op=.9)
    for r in (70, 46, 22):  # target
        for _ in range(2):
            p.arc(W * .86, H * .36, r, r, p.r.uniform(0, 6.28), 6.1, w=1.0, op=.7)
    p.ball(W * .86, H * .36, 10, n=24)
    p.arc(W * .86, H * .36, 96, 96, 3.5, 2.3, w=2.2, op=.75, col=ACC)


@scene("ex-judo", 55)
def _(p, W, H):
    ground_line(p, W * .08, W * .92, H * .93)
    athlete(p, "stand", W * .38, H * .93, 6.4, motion=False,
            extra=dict(t=150, ls=78, le=104, rs=96, re=118, lh=-36, lk=-14, rh=42, rk=4))
    athlete(p, "stand", W * .64, H * .8, 6.0, True, walks=3000,
            extra=dict(t=212, ls=-140, le=-120, rs=60, re=20, lh=120, lk=150, rh=70, rk=95))
    p.arc(W * .52, H * .45, W * .36, H * .36, 3.6, 2.2, w=2.2, op=.7, col=ACC)


@scene("ex-tabletennis", 56)
def _(p, W, H):
    ground_line(p, W * .06, W * .94, H * .94)
    J = athlete(p, "stand", W * .3, H * .93, 6.6,
                extra=dict(t=160, ls=-50, le=-80, rs=104, re=62, lh=-32, lk=-18, rh=38, rk=10))
    h = J["hdR"]
    p.ball(h[0] + 16, h[1] - 8, 20, n=40)  # bat
    ty = H * .6
    seg(p, (W * .5, ty), (W * .97, ty), n=4, w=2.0)
    seg(p, (W * .52, ty + 14), (W * .97, ty + 14), n=2, w=1.2, op=.6)
    seg(p, (W * .73, ty), (W * .73, ty - 50), n=3, w=1.4)
    for x in (W * .55, W * .93):
        seg(p, (x, ty + 14), (x, H * .93), n=2, w=1.3, op=.7)
    p.ball(W * .62, H * .38, 9, n=20)
    p.arc(W * .5, H * .44, W * .18, H * .12, 3.0, 1.8, w=2.2, op=.75, col=ACC)


if __name__ == "__main__":
    only = set(sys.argv[2:])
    for sc in SCENES:
        if not only or sc[0] in only:
            render(*sc); print("rendered", sc[0])
