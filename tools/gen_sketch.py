"""Modern pencil-scribble sketches of athletes for Back an Athlete.
Graphite lines (several jittered passes), hatching, motion strokes and a bold orange brush accent."""
import math, os, random, sys, runpy

_argv = sys.argv[:]; import tempfile; sys.argv = [_argv[0], tempfile.mkdtemp()]
G = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "gen_art.py"), run_name="lib")
POSES, d, add = G["POSES"], G["d"], G["add"]
sys.argv = _argv
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

INK, PAPER, ACC, ACC2 = "#22252B", "#F7F5F0", "#FF5A1F", "#FFB020"


def f(n):
    return f"{n:.1f}"


class Sk:
    def __init__(self, seed):
        self.r = random.Random(seed)
        self.o = []
        self.n = 0

    def j(self, a=1.0):
        return self.r.uniform(-a, a)

    def line(self, pts, w=1.3, op=0.75, passes=2, jit=0.9, col=INK):
        for _ in range(passes):
            q = [(x + self.j(jit), y + self.j(jit)) for x, y in pts]
            dd = f"M{f(q[0][0])} {f(q[0][1])}" + "".join(
                f"Q{f(q[i][0] + self.j(jit))} {f(q[i][1] + self.j(jit))} {f((q[i][0]+q[i+1][0])/2)} {f((q[i][1]+q[i+1][1])/2)}" for i in range(len(q) - 1)) + f"L{f(q[-1][0])} {f(q[-1][1])}"
            self.o.append(f'<path d="{dd}" fill="none" stroke="{col}" stroke-width="{w + self.j(.3):.2f}" stroke-opacity="{op + self.j(.12):.2f}" stroke-linecap="round" vector-effect="non-scaling-stroke"/>')

    def seg_pts(self, a, b, k=6):
        return [(a[0] + (b[0] - a[0]) * i / k, a[1] + (b[1] - a[1]) * i / k) for i in range(k + 1)]

    def capsule(self, a, b, r, passes=2):
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L * r, dx / L * r
        self.line(self.seg_pts((a[0] + nx, a[1] + ny), (b[0] + nx, b[1] + ny)), passes=passes)
        self.line(self.seg_pts((a[0] - nx, a[1] - ny), (b[0] - nx, b[1] - ny)), passes=passes)
        ang = math.atan2(dy, dx)
        for c, s0 in ((b, ang - math.pi / 2), (a, ang + math.pi / 2)):
            self.line([(c[0] + math.cos(s0 + t * math.pi / 6) * r, c[1] + math.sin(s0 + t * math.pi / 6) * r) for t in range(7)], passes=1, op=.6)

    def chain(self, pts, r0, r1, passes=2, op=.8):
        k = 5
        P = []
        for i in range(len(pts) - 1):
            a, b = pts[i], pts[i + 1]
            for t in range(k):
                P.append((a[0] + (b[0] - a[0]) * t / k, a[1] + (b[1] - a[1]) * t / k))
        P.append(pts[-1])
        n = len(P)
        L, R = [], []
        for i, p in enumerate(P):
            q0, q1 = P[max(0, i - 1)], P[min(n - 1, i + 1)]
            dx, dy = q1[0] - q0[0], q1[1] - q0[1]
            ln = math.hypot(dx, dy) or 1
            r = r0 + (r1 - r0) * i / (n - 1)
            nx, ny = -dy / ln * r, dx / ln * r
            L.append((p[0] + nx, p[1] + ny)); R.append((p[0] - nx, p[1] - ny))
        self.line(L, passes=passes, op=op); self.line(R, passes=passes, op=op)
        e = pts[-1]
        self.circle(e, r1 * 1.15, passes=1, op=op * .8)
        # gesture line through the limb
        self.line(P, passes=1, w=.8, op=.35, jit=1.4)

    def circle(self, c, r, passes=3, op=.8, col=INK, w=1.3):
        for p in range(passes):
            st = self.r.uniform(0, 6.28)
            pts = [(c[0] + math.cos(st + t * 0.5) * (r + self.j(.6)), c[1] + math.sin(st + t * 0.5) * (r + self.j(.6))) for t in range(14)]
            self.line(pts, passes=1, op=op, col=col, w=w)

    def hatch(self, poly, gap=2.6, ang=-0.8):
        self.n += 1
        cid = f"h{self.n}"
        xs, ys = [p[0] for p in poly], [p[1] for p in poly]
        cx, cy, R = sum(xs) / len(xs), sum(ys) / len(ys), max(max(xs) - min(xs), max(ys) - min(ys))
        lines = []
        k = -R
        while k < R:
            x0, y0 = cx + math.cos(ang + 1.57) * k - math.cos(ang) * R, cy + math.sin(ang + 1.57) * k - math.sin(ang) * R
            x1, y1 = x0 + math.cos(ang) * 2 * R, y0 + math.sin(ang) * 2 * R
            lines.append(f"M{f(x0)} {f(y0)}L{f(x1)} {f(y1)}")
            k += gap
        pts = " ".join(f"{f(x)},{f(y)}" for x, y in poly)
        self.o.append(f'<clipPath id="{cid}"><polygon points="{pts}"/></clipPath>'
                      f'<path d="{"".join(lines)}" clip-path="url(#{cid})" stroke="{INK}" stroke-opacity=".38" stroke-width=".9" vector-effect="non-scaling-stroke"/>')


def athlete(sk, pose, x, y, s, flip=False, props=(), extra=None):
    P = dict(POSES[pose]); P.update(extra or {})
    hip = (0.0, -44.0)
    td = d(P["t"]); perp = (-td[1], td[0])
    neck = add(hip, td, 34); waist = add(hip, td, 15); head = add(neck, td, 12)
    shL = add(add(neck, perp, -7), td, -2); shR = add(add(neck, perp, 7), td, -2)
    elL = add(shL, d(P["ls"]), 18); hdL = add(elL, d(P["le"]), 17)
    elR = add(shR, d(P["rs"]), 18); hdR = add(elR, d(P["re"]), 17)
    hpL = add(hip, perp, -4); hpR = add(hip, perp, 4)
    knL = add(hpL, d(P["lh"]), 22); ftL = add(knL, d(P["lk"]), 22)
    knR = add(hpR, d(P["rh"]), 22); ftR = add(knR, d(P["rk"]), 22)
    sx = -s if flip else s
    sk.o.append(f'<g transform="translate({f(x)},{f(y)}) scale({f(sx)},{f(s)})">')
    torso = [add(neck, perp, 10.5), add(waist, perp, 6.5), add(hip, perp, 8.5), add(hip, perp, -8.5), add(waist, perp, -6.5), add(neck, perp, -10.5)]
    sk.o.append(f'<polygon points="{" ".join(f"{f(a)},{f(b)}" for a, b in torso)}" fill="{PAPER}"/>')
    # back limbs lighter
    sk.chain([hpL, knL, ftL], 4.8, 2.8, passes=1, op=.55)
    sk.chain([shL, elL, hdL], 3.4, 2.2, passes=1, op=.55)
    sk.hatch(torso)
    sk.line(torso + [torso[0]], passes=2, op=.85)
    sk.chain([hpR, knR, ftR], 5.0, 3.0, passes=2, op=.85)
    sk.chain([shR, elR, hdR], 3.6, 2.4, passes=2, op=.85)
    sk.o.append(f'<circle cx="{f(head[0])}" cy="{f(head[1])}" r="7.6" fill="{PAPER}"/>')
    sk.circle(head, 7.6)
    if "gloves" in props:
        for h in (hdL, hdR):
            sk.o.append(f'<circle cx="{f(h[0])}" cy="{f(h[1])}" r="5" fill="{ACC}" fill-opacity=".9"/>'); sk.circle(h, 5, passes=2)
    if "bar" in props:
        a, b = (hdL[0] - 16, hdL[1]), (hdR[0] + 16, hdR[1])
        sk.line([a, b], passes=3, w=1.6, op=.9)
        for p in (a, b):
            sk.o.append(f'<rect x="{f(p[0]-3)}" y="{f(p[1]-10)}" width="6" height="20" rx="2" fill="{ACC}"/>')
    if "stick" in props:
        sk.line([(hdR[0] - 3, hdR[1] - 4), (hdR[0] + 18, -3), (hdR[0] + 26, -6)], passes=3, w=1.5, op=.9)
        sk.o.append(f'<circle cx="{f(hdR[0]+34)}" cy="-3.5" r="3.2" fill="{ACC}"/>')
    if "bow" in props:
        ad = d(P["re"]); ap = (-ad[1], ad[0]); H = hdR
        t1, t2, cp = add(H, ap, 25), add(H, ap, -25), add(H, ad, 15)
        sk.line([t1, ((t1[0]+cp[0])/2 + ad[0]*4, (t1[1]+cp[1])/2 + ad[1]*4), cp, ((t2[0]+cp[0])/2 + ad[0]*4, (t2[1]+cp[1])/2 + ad[1]*4), t2], passes=3, w=1.5, op=.9)
        sk.line([t1, hdL, t2], passes=1, w=.8, op=.6)
        tip = add(H, ad, 20)
        sk.line([hdL, tip], passes=2, w=1.1, op=.9, col=ACC)
    if "wheelchair" in props:
        c = add(hip, (-4, 9))
        sk.o.append(f'<circle cx="{f(c[0])}" cy="{f(c[1])}" r="21" fill="none" stroke="{ACC}" stroke-width="3" stroke-opacity=".9" vector-effect="non-scaling-stroke"/>')
        sk.circle(c, 21, passes=2); sk.circle(c, 3, passes=1)
        fw = (hip[0] + 44, hip[1] + 25)
        sk.line([(hip[0], hip[1] + 6), fw], passes=2); sk.circle(fw, 5, passes=2)
    sk.o.append("</g>")
    return (x + ftR[0] * sx, y)


def speed(sk, x, y, n=5, L=70, gap=9):
    for i in range(n):
        yy = y + i * gap
        sk.line([(x - L - i * 6, yy), (x - 10 - i * 3, yy)], passes=1, w=1.2, op=.45)


def brush(sk, x0, y0, x1, y1, w=46, bend=-30, col=ACC):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + bend
    for k, (ww, op) in enumerate(((w, .92), (w * .7, .5), (w * .25, .35))):
        o = k * 4
        sk.o.append(f'<path d="M{f(x0)} {f(y0+o)}Q{f(mx+sk.j(8))} {f(my+o)} {f(x1)} {f(y1+o)}" fill="none" stroke="{col}" stroke-width="{f(ww)}" stroke-opacity="{op}" stroke-linecap="round"/>')


def sun(sk, x, y, r, col=ACC):
    pts = []
    for t in range(90):
        a = t / 90 * 6.283
        rr = r + sk.j(r * .01)
        pts.append(f"{f(x + math.cos(a) * rr)},{f(y + math.sin(a) * rr)}")
    sk.o.append(f'<polygon points="{" ".join(pts)}" fill="{col}" fill-opacity=".95"/>')
    for i in range(5):
        sk.o.append(f'<path d="M{f(x - r*.7)} {f(y + r*.55 + i*7)}h{f(r*1.4)}" stroke="{PAPER}" stroke-opacity=".35" stroke-width="2"/>')


def ground(sk, x0, x1, y):
    sk.line([(x0, y), ((x0 + x1) / 2, y + 1), (x1, y)], passes=2, w=1.1, op=.55)
    for i in range(int((x1 - x0) / 14)):
        xx = x0 + 10 + i * 14 + sk.j(3)
        sk.line([(xx, y + 4), (xx - 8, y + 12)], passes=1, w=.9, op=.3)


def scene(name, w, h, seed, build, title):
    sk = Sk(seed)
    sk.o.append(f'<rect width="{w}" height="{h}" fill="{PAPER}"/>')
    build(sk, w, h)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{title}"><title>{title}</title>'
           + "".join(sk.o) + "</svg>")
    open(os.path.join(OUT, name + ".svg"), "w").write(svg)


def track(sk, w, h):
    sun(sk, w * .6, h * .42, w * .36)
    ground(sk, 20, w - 20, h * .92)
    speed(sk, w * .2, h * .5, n=6, L=110, gap=12)
    athlete(sk, "sprint", w * .3, h * .92, 4.6)
    athlete(sk, "sprint", w * .68, h * .92, 5.4)


def wrestling(sk, w, h):
    sun(sk, w * .5, h * .42, h * .34)
    ground(sk, 30, w - 30, h * .93)
    athlete(sk, "wrestle", w * .38, h * .93, 4.4)
    athlete(sk, "wrestle", w * .64, h * .93, 4.4, True)


def boxing(sk, w, h):
    sun(sk, w * .32, h * .4, h * .32)
    ground(sk, 30, w - 30, h * .93)
    athlete(sk, "punch", w * .3, h * .93, 4.6, props=("gloves",))
    athlete(sk, "guard", w * .76, h * .93, 4.4, True, props=("gloves",))


def hockey(sk, w, h):
    sun(sk, w * .62, h * .4, h * .34)
    ground(sk, 20, w - 20, h * .92)
    speed(sk, w * .26, h * .46, n=6, L=120, gap=12)
    athlete(sk, "hockey", w * .38, h * .92, 4.8, props=("stick",))


def archery(sk, w, h):
    sun(sk, w * .82, h * .3, h * .2, col=ACC2)
    ground(sk, 20, w - 20, h * .92)
    athlete(sk, "archer", w * .3, h * .92, 4.8, props=("bow",))
    tx, ty = w * .82, h * .3
    for r in (h * .14, h * .08):
        sk.circle((tx, ty), r, passes=2, op=.85)
    sk.o.append(f'<circle cx="{f(tx)}" cy="{f(ty)}" r="{f(h*.035)}" fill="{ACC}"/>')


def para(sk, w, h):
    sun(sk, w * .58, h * .4, h * .34)
    ground(sk, 20, w - 20, h * .93)
    speed(sk, w * .32, h * .55, n=7, L=140, gap=12)
    athlete(sk, "seated", w * .48, h * .8, 4.3, props=("wheelchair",))


def lifting(sk, w, h):
    sun(sk, w * .5, h * .3, h * .26)
    ground(sk, 30, w - 30, h * .94)
    athlete(sk, "lift", w * .5, h * .94, 4.6, props=("bar",))


def football(sk, w, h):
    sun(sk, w * .3, h * .36, h * .3)
    ground(sk, 20, w - 20, h * .93)
    athlete(sk, "kick", w * .4, h * .93, 4.6)
    sk.o.append(f'<circle cx="{f(w*.8)}" cy="{f(h*.38)}" r="20" fill="{PAPER}"/>'); sk.circle((w * .8, h * .38), 20, passes=3)
    speed(sk, w * .76, h * .34, n=4, L=60, gap=10)


def coach(sk, w, h):
    sun(sk, w * .4, h * .4, h * .32)
    ground(sk, 20, w - 20, h * .93)
    athlete(sk, "guard", w * .36, h * .93, 4.4, props=("gloves",))
    athlete(sk, "coach", w * .74, h * .93, 4.3, True)


S = [("sk-track", 800, 900, 1, track, "Pencil sketch of two sprinters racing to the line"),
     ("sk-wrestling", 800, 600, 2, wrestling, "Pencil sketch of two wrestlers locked together"),
     ("sk-boxing", 800, 600, 3, boxing, "Pencil sketch of two boxers mid-bout"),
     ("sk-hockey", 800, 600, 4, hockey, "Pencil sketch of a hockey player driving the ball"),
     ("sk-archery", 800, 600, 5, archery, "Pencil sketch of an archer aiming at the target"),
     ("sk-para", 800, 600, 6, para, "Pencil sketch of a wheelchair racer at speed"),
     ("sk-lifting", 800, 600, 7, lifting, "Pencil sketch of a weightlifter holding the bar overhead"),
     ("sk-football", 800, 600, 8, football, "Pencil sketch of a footballer striking the ball"),
     ("sk-coach", 800, 600, 9, coach, "Pencil sketch of a boxer training with her coach")]
for args in S:
    scene(*args)
print("sketches", len(S))
