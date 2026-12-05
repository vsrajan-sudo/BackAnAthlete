"""Generate Khel's original folk-art-inspired SVG illustrations.

Every illustration is drawn from scratch: a simple jointed figure renderer
plus per-tradition styling (Warli, Gond, Bhil, Madhubani, Pattachitra,
Phulkari, Naga, Manipuri, Kalamkari, Sohrai, Kerala mural, Kolam).
"""
import math, os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "art"
os.makedirs(OUT, exist_ok=True)

# palette
RED = "#9A3B22"      # earth red
RED_D = "#6E2416"
TUR = "#E2A42B"      # turmeric
TUR_L = "#F2C96B"
IND = "#26306A"      # indigo
IND_D = "#161C45"
CRM = "#FAF3E6"      # cream
CRM_D = "#EBDDC3"
INK = "#22201C"
GRN = "#2F5A3A"
ORG = "#D9662B"
PNK = "#C8456B"


def d(a):
    r = math.radians(a)
    return (math.sin(r), math.cos(r))


def add(p, v, k=1.0):
    return (p[0] + v[0] * k, p[1] + v[1] * k)


def f(n):
    return f"{n:.1f}"


def pts(*ps):
    return " ".join(f"{f(x)},{f(y)}" for x, y in ps)


# ---------------------------------------------------------------- poses
POSES = {
    "stand": dict(t=180, ls=-15, le=-8, rs=15, re=8, lh=-8, lk=-4, rh=8, rk=4),
    "cheer": dict(t=180, ls=-150, le=-165, rs=150, re=165, lh=-10, lk=-4, rh=10, rk=4),
    "run": dict(t=163, ls=-55, le=-10, rs=60, re=150, lh=-40, lk=-105, rh=105, rk=15),
    "sprint": dict(t=155, ls=-70, le=-20, rs=75, re=160, lh=-50, lk=-120, rh=115, rk=20),
    "raid": dict(t=135, ls=-70, le=-35, rs=105, re=98, lh=-48, lk=-22, rh=62, rk=8),
    "defend": dict(t=160, ls=70, le=110, rs=80, re=120, lh=-35, lk=-5, rh=35, rk=5),
    "crouch": dict(t=115, ls=-25, le=5, rs=75, re=60, lh=-20, lk=-95, rh=95, rk=-5),
    "khosit": dict(t=150, ls=40, le=20, rs=60, re=30, lh=95, lk=-10, rh=100, rk=0),
    "wrestle": dict(t=128, ls=80, le=100, rs=100, re=80, lh=-42, lk=-12, rh=38, rk=2),
    "archer": dict(t=180, ls=96, le=-84, rs=90, re=90, lh=-24, lk=-12, rh=24, rk=12),
    "archer_up": dict(t=184, ls=138, le=-42, rs=132, re=132, lh=-24, lk=-12, rh=26, rk=14),
    "hockey": dict(t=138, ls=35, le=48, rs=58, re=28, lh=-40, lk=-95, rh=85, rk=10),
    "guard": dict(t=172, ls=40, le=168, rs=62, re=158, lh=-22, lk=-10, rh=24, rk=8),
    "punch": dict(t=165, ls=38, le=168, rs=94, re=92, lh=-30, lk=-12, rh=30, rk=6),
    "lift": dict(t=180, ls=-155, le=-178, rs=155, re=178, lh=-38, lk=-8, rh=38, rk=8),
    "malla": dict(t=8, ls=-35, le=-95, rs=-15, re=-85, lh=182, lk=182, rh=140, rk=205),
    "seated": dict(t=168, ls=30, le=10, rs=55, re=25, lh=88, lk=2, rh=92, rk=4),
    "kalari": dict(t=172, ls=-100, le=-80, rs=115, re=150, lh=-62, lk=-58, rh=72, rk=2),
    "kick": dict(t=200, ls=-120, le=-150, rs=150, re=120, lh=-10, lk=-5, rh=110, rk=100),
    "coach": dict(t=180, ls=-15, le=-8, rs=40, re=110, lh=-8, lk=-4, rh=8, rk=4),
}


# ---------------------------------------------------------------- styles
STYLES = {
    "warli": dict(kind="tri", torso=(12, 0.8, 10), fill=CRM, line=CRM, lw=2.6),
    "aipan": dict(kind="tri", torso=(12, 0.8, 10), fill="#FFF8EC", line="#FFF8EC", lw=2.4),
    "gond": dict(kind="solid", torso=(10, 7, 9), fill="url(#gond)", solid=IND, line=INK, lw=7, eye=True),
    "bhil": dict(kind="solid", torso=(10, 7, 9), fill="url(#bhil)", solid=RED, line=INK, lw=7, eye=True),
    "madhubani": dict(kind="solid", torso=(10, 6.5, 9), fill="url(#madhu)", solid=PNK, line=INK, lw=7, eye=True, double=True),
    "patta": dict(kind="solid", torso=(10, 6.5, 9), fill=TUR, solid=TUR, line=INK, lw=7, eye=True, double=True),
    "phulkari": dict(kind="solid", torso=(10, 6.5, 9), fill="url(#phul)", solid=TUR, line=RED_D, lw=7),
    "naga": dict(kind="solid", torso=(10, 7, 9), fill="url(#naga)", solid=CRM, line=CRM, lw=6.5),
    "manipuri": dict(kind="solid", torso=(10, 7, 9), fill="url(#mani)", solid=CRM, line=INK, lw=7),
    "kalamkari": dict(kind="solid", torso=(10, 6.5, 9), fill="url(#kalam)", solid="#B5532E", line="#3B2416", lw=7, eye=True),
    "sohrai": dict(kind="solid", torso=(10, 6.5, 9), fill="url(#sohrai)", solid="#F4E6CF", line="#3B2416", lw=6.5),
    "kerala": dict(kind="solid", torso=(10, 7, 9), fill="url(#kerala)", solid=TUR, line=RED_D, lw=7, eye=True),
    "kolam": dict(kind="line", torso=(9, 6, 8), fill="none", line=CRM, lw=2.4),
}


def defs():
    return f"""<defs>
<pattern id="gond" width="7" height="6" patternUnits="userSpaceOnUse"><rect width="7" height="6" fill="{IND}"/><path d="M1 3h3" stroke="{TUR_L}" stroke-width="1.1" stroke-linecap="round"/><circle cx="5.6" cy="1" r=".7" fill="{CRM}"/></pattern>
<pattern id="bhil" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="{RED}"/><circle cx="2" cy="2" r="1.2" fill="{TUR_L}"/><circle cx="6" cy="2" r="1.2" fill="{CRM}"/><circle cx="2" cy="6" r="1.2" fill="{CRM}"/><circle cx="6" cy="6" r="1.2" fill="#6FA8C8"/></pattern>
<pattern id="madhu" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="5" height="5" fill="{PNK}"/><path d="M0 0v5" stroke="{INK}" stroke-width="1"/></pattern>
<pattern id="phul" width="10" height="10" patternUnits="userSpaceOnUse"><rect width="10" height="10" fill="{TUR}"/><path d="M5 1l4 4-4 4-4-4z" fill="{ORG}"/><path d="M5 3.5l1.5 1.5-1.5 1.5-1.5-1.5z" fill="{TUR_L}"/></pattern>
<pattern id="naga" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="{RED}"/><rect y="4" width="12" height="2" fill="{CRM}"/><rect y="8" width="12" height="2" fill="{INK}"/></pattern>
<pattern id="mani" width="10" height="9" patternUnits="userSpaceOnUse"><rect width="10" height="9" fill="{CRM}"/><path d="M0 9l5-6 5 6z" fill="{RED}"/></pattern>
<pattern id="kalam" width="9" height="9" patternUnits="userSpaceOnUse"><rect width="9" height="9" fill="#B5532E"/><circle cx="4.5" cy="4.5" r="2" fill="none" stroke="#3B2416" stroke-width=".9"/><circle cx="4.5" cy="4.5" r=".7" fill="{TUR_L}"/></pattern>
<pattern id="sohrai" width="5" height="5" patternUnits="userSpaceOnUse"><rect width="5" height="5" fill="#F4E6CF"/><path d="M1 0v5" stroke="#3B2416" stroke-width="1.1"/></pattern>
<pattern id="kerala" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="{TUR}"/><path d="M0 8l8-8" stroke="{RED_D}" stroke-width="1"/><circle cx="2" cy="2" r=".8" fill="{GRN}"/></pattern>
<pattern id="dots" width="10" height="10" patternUnits="userSpaceOnUse"><circle cx="5" cy="5" r="1.1" fill="{CRM}" opacity=".55"/></pattern>
</defs>"""


def figure(pose, x, y, s=1.0, flip=False, style="warli", props=(), extra=None):
    P = dict(POSES[pose])
    if extra:
        P.update(extra)
    st = STYLES[style]
    ws, ww, wh = st["torso"]
    hip = (0.0, -44.0)
    td = d(P["t"])
    perp = (-td[1], td[0])
    neck = add(hip, td, 34)
    waist = add(hip, td, 15)
    head = add(neck, td, 11)
    sh_k = 0.75 if st["kind"] == "tri" else 0.45
    shL = add(add(neck, perp, -ws * sh_k), td, -2)
    shR = add(add(neck, perp, ws * sh_k), td, -2)
    elL = add(shL, d(P["ls"]), 18); hdL = add(elL, d(P["le"]), 17)
    elR = add(shR, d(P["rs"]), 18); hdR = add(elR, d(P["re"]), 17)
    hpL = add(hip, perp, -wh * 0.45); hpR = add(hip, perp, wh * 0.45)
    knL = add(hpL, d(P["lh"]), 22); ftL = add(knL, d(P["lk"]), 22)
    knR = add(hpR, d(P["rh"]), 22); ftR = add(knR, d(P["rk"]), 22)
    torso = [add(neck, perp, ws), add(waist, perp, ww), add(hip, perp, wh),
             add(hip, perp, -wh), add(waist, perp, -ww), add(neck, perp, -ws)]

    o = []
    sx = -s if flip else s
    o.append(f'<g transform="translate({f(x)},{f(y)}) scale({f(sx)},{f(s)})">')

    def limb(a, b, c):
        p = f'M{f(a[0])} {f(a[1])}L{f(b[0])} {f(b[1])}L{f(c[0])} {f(c[1])}'
        if st["kind"] in ("tri", "line"):
            return f'<path d="{p}" fill="none" stroke="{st["line"]}" stroke-width="{st["lw"]}" stroke-linecap="round" stroke-linejoin="round"/>'
        w = st["lw"]
        return (f'<path d="{p}" fill="none" stroke="{st["line"]}" stroke-width="{w + 2.4}" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<path d="{p}" fill="none" stroke="{st["solid"]}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')

    back = [limb(hpL, knL, ftL), limb(shL, elL, hdL)]
    front = [limb(hpR, knR, ftR), limb(shR, elR, hdR)]

    # props behind body
    if "wheelchair" in props:
        c = add(hip, (-4, 9))
        o.append(f'<circle cx="{f(c[0])}" cy="{f(c[1])}" r="21" fill="none" stroke="{st["line"]}" stroke-width="3"/>')
        o.append(f'<circle cx="{f(c[0])}" cy="{f(c[1])}" r="15" fill="none" stroke="{st.get("solid", st["line"])}" stroke-width="1.6" stroke-dasharray="3 3"/>')
        fw = (hip[0] + 44, hip[1] + 25)
        o.append(f'<path d="M{f(hip[0])} {f(hip[1]+6)}L{f(fw[0])} {f(fw[1])}" stroke="{st["line"]}" stroke-width="2.6" stroke-linecap="round"/>')
        o.append(f'<circle cx="{f(fw[0])}" cy="{f(fw[1])}" r="5" fill="none" stroke="{st["line"]}" stroke-width="2.4"/>')

    o += back
    if st["kind"] == "tri":
        o.append(f'<polygon points="{pts(torso[0], torso[1], torso[5])}" fill="{st["fill"]}"/>')
        o.append(f'<polygon points="{pts(torso[2], torso[4], torso[3])}" fill="{st["fill"]}"/>')
        o.append(f'<circle cx="{f(head[0])}" cy="{f(head[1])}" r="7.5" fill="{st["fill"]}"/>')
    elif st["kind"] == "line":
        o.append(f'<polygon points="{pts(*torso)}" fill="none" stroke="{st["line"]}" stroke-width="{st["lw"]}" stroke-linejoin="round"/>')
        o.append(f'<circle cx="{f(head[0])}" cy="{f(head[1])}" r="7.5" fill="none" stroke="{st["line"]}" stroke-width="{st["lw"]}"/>')
    else:
        o.append(f'<polygon points="{pts(*torso)}" fill="{st["fill"]}" stroke="{st["line"]}" stroke-width="1.8" stroke-linejoin="round"/>')
        if st.get("double"):
            inner = [add(hip, td, 3), add(neck, td, -3)]
            o.append(f'<path d="M{f(inner[0][0])} {f(inner[0][1])}L{f(inner[1][0])} {f(inner[1][1])}" stroke="{st["line"]}" stroke-width=".8" opacity=".6"/>')
        o.append(f'<circle cx="{f(head[0])}" cy="{f(head[1])}" r="8" fill="{st["solid"]}" stroke="{st["line"]}" stroke-width="1.8"/>')
        if st.get("eye"):
            e = add(add(head, perp, 3.2), td, 1.5)
            o.append(f'<ellipse cx="{f(e[0])}" cy="{f(e[1])}" rx="2.1" ry="1.2" fill="{CRM}" stroke="{st["line"]}" stroke-width=".7"/><circle cx="{f(e[0]+.5)}" cy="{f(e[1])}" r=".8" fill="{INK}"/>')
    o += front

    lc = st["line"]
    if "crown" in props:
        b = add(head, td, 6)
        tip = add(head, td, 17)
        o.append(f'<path d="M{f(b[0]-7)} {f(b[1])}L{f(b[0]-5)} {f(b[1]-8)}L{f(b[0]-2)} {f(b[1]-3)}L{f(tip[0])} {f(tip[1])}L{f(b[0]+2)} {f(b[1]-3)}L{f(b[0]+5)} {f(b[1]-8)}L{f(b[0]+7)} {f(b[1])}Z" fill="{TUR}" stroke="{INK}" stroke-width="1.2" stroke-linejoin="round"/>')
    if "feather" in props:
        b = add(add(head, td, 5), perp, -4)
        o.append(f'<path d="M{f(b[0])} {f(b[1])}q-8 -10 -4 -20q6 10 4 20z" fill="{TUR}" stroke="{INK}" stroke-width="1"/>')
    if "gloves" in props:
        for h in (hdL, hdR):
            o.append(f'<circle cx="{f(h[0])}" cy="{f(h[1])}" r="5" fill="{RED}" stroke="{lc}" stroke-width="1.4"/>')
    if "bar" in props:
        a, b = (hdL[0] - 14, hdL[1]), (hdR[0] + 14, hdR[1])
        o.append(f'<path d="M{f(a[0])} {f(a[1])}L{f(b[0])} {f(b[1])}" stroke="{lc}" stroke-width="2.6"/>')
        for p in (a, b):
            o.append(f'<rect x="{f(p[0]-3)}" y="{f(p[1]-9)}" width="6" height="18" rx="1.5" fill="{RED}" stroke="{lc}" stroke-width="1.2"/>')
    if "stick" in props:
        h = hdR
        o.append(f'<path d="M{f(h[0]-3)} {f(h[1]-4)}L{f(h[0]+18)} -3q4 3 9 -1" fill="none" stroke="{lc}" stroke-width="2.8" stroke-linecap="round"/>')
        o.append(f'<circle cx="{f(h[0]+34)}" cy="-3.5" r="3" fill="{CRM}" stroke="{lc}" stroke-width="1"/>')
    if "clipboard" in props:
        h = hdR
        o.append(f'<rect x="{f(h[0]-2)}" y="{f(h[1]-12)}" width="11" height="14" rx="1" fill="{CRM}" stroke="{lc}" stroke-width="1.3"/><path d="M{f(h[0]+1)} {f(h[1]-7)}h5M{f(h[0]+1)} {f(h[1]-4)}h5" stroke="{lc}" stroke-width=".9"/>')
    if "bow" in props:
        aim = P["re"]
        ad = d(aim); ap = (-ad[1], ad[0])
        H = hdR
        t1 = add(H, ap, 24); t2 = add(H, ap, -24); cp = add(H, ad, 14)
        o.append(f'<path d="M{f(t1[0])} {f(t1[1])}Q{f(cp[0])} {f(cp[1])} {f(t2[0])} {f(t2[1])}" fill="none" stroke="{lc}" stroke-width="2.6" stroke-linecap="round"/>')
        o.append(f'<path d="M{f(t1[0])} {f(t1[1])}L{f(hdL[0])} {f(hdL[1])}L{f(t2[0])} {f(t2[1])}" fill="none" stroke="{lc}" stroke-width=".9"/>')
        tip = add(H, ad, 18)
        o.append(f'<path d="M{f(hdL[0])} {f(hdL[1])}L{f(tip[0])} {f(tip[1])}" stroke="{lc}" stroke-width="1.5"/>')
        a1 = add(add(tip, ad, -5), ap, 3); a2 = add(add(tip, ad, -5), ap, -3)
        o.append(f'<polygon points="{pts(tip, a1, a2)}" fill="{lc}"/>')
    o.append("</g>")
    return "".join(o)


def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">'
            f'<title>{title}</title>{defs()}{body}</svg>')


def save(name, w, h, body, title):
    with open(os.path.join(OUT, name + ".svg"), "w") as fh:
        fh.write(svg(w, h, body, title))


# ---------------------------------------------------------------- frames & motifs
def warli_sun(cx, cy, r, c=CRM):
    rays = "".join(f'<path d="M{f(cx+math.cos(a)*(r+3))} {f(cy+math.sin(a)*(r+3))}L{f(cx+math.cos(a)*(r+9))} {f(cy+math.sin(a)*(r+9))}"/>' for a in [i*math.pi/6 for i in range(12)])
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{c}" stroke-width="2.4"/><circle cx="{cx}" cy="{cy}" r="{r*.45}" fill="{c}"/><g stroke="{c}" stroke-width="2" stroke-linecap="round">{rays}</g>'


def warli_tree(x, y, h, c=CRM):
    o = [f'<path d="M{x} {y}V{y-h}" stroke="{c}" stroke-width="3"/>']
    for i in range(5):
        yy = y - h * 0.35 - i * h * 0.13
        L = h * (0.32 - i * 0.05)
        o.append(f'<path d="M{x} {yy}l{-L} {-L*.6}M{x} {yy}l{L} {-L*.6}" stroke="{c}" stroke-width="2" stroke-linecap="round"/>')
        for k in (-1, 1):
            o.append(f'<circle cx="{f(x+k*L)}" cy="{f(yy-L*.6)}" r="2.6" fill="{c}"/>')
    return "".join(o)


def zigzag(x0, x1, y, amp, step, c, sw=2):
    p = [f"M{x0} {y}"]
    x = x0; up = True
    while x < x1:
        x += step
        p.append(f"L{x} {y - amp if up else y}")
        up = not up
    return f'<path d="{"".join(p)}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linejoin="round"/>'


def dot_row(x0, x1, y, step, r, c):
    return "".join(f'<circle cx="{f(x)}" cy="{y}" r="{r}" fill="{c}"/>' for x in frange(x0, x1, step))


def frange(a, b, s):
    x = a
    while x <= b:
        yield x
        x += s


def diamond_band(x0, x1, y, size, c1, c2):
    o = []
    for x in frange(x0, x1, size * 2):
        o.append(f'<path d="M{f(x)} {f(y)}l{size} {-size}l{size} {size}l{-size} {size}z" fill="{c1}"/>')
        o.append(f'<path d="M{f(x+size*.55)} {f(y)}l{size*.45} {-size*.45}l{size*.45} {size*.45}l{-size*.45} {size*.45}z" fill="{c2}"/>')
    return "".join(o)


def petal_band(x0, x1, y, step, c, bg):
    o = [f'<rect x="{x0}" y="{y-7}" width="{x1-x0}" height="14" fill="{bg}"/>']
    for x in frange(x0 + step / 2, x1, step):
        o.append(f'<ellipse cx="{f(x)}" cy="{y}" rx="{step*.32}" ry="4.2" fill="{c}" stroke="{INK}" stroke-width=".8"/>')
    return "".join(o)


def fish(x, y, s, c, flip=False):
    sx = -s if flip else s
    return (f'<g transform="translate({f(x)},{f(y)}) scale({f(sx)},{f(s)})">'
            f'<path d="M-14 0q10-10 22 0q-12 10-22 0z" fill="{c}" stroke="{INK}" stroke-width="1.2"/>'
            f'<path d="M8 0l8-6v12z" fill="{c}" stroke="{INK}" stroke-width="1.2"/>'
            f'<circle cx="-8" cy="-1" r="1.6" fill="{INK}"/>'
            f'<path d="M-3 -5v10M1 -5v10" stroke="{INK}" stroke-width=".7"/></g>')


def gond_leaf(x, y, s, rot, c=GRN):
    return (f'<g transform="translate({f(x)},{f(y)}) rotate({rot}) scale({s})">'
            f'<path d="M0 0q14 -18 0 -44q-14 26 0 44z" fill="{c}" stroke="{INK}" stroke-width="1.2"/>'
            f'<path d="M0 -2v-38" stroke="{CRM}" stroke-width="1"/>'
            + "".join(f'<path d="M0 {-8-i*7}l{5-i*.5} -5M0 {-8-i*7}l{-5+i*.5} -5" stroke="{TUR_L}" stroke-width="1"/>' for i in range(5))
            + "</g>")


def spiral(x, y, r, c, sw=1.6):
    p = []
    for i in range(0, 60):
        a = i * 0.35; rr = r * i / 60
        p.append(f"{'M' if i == 0 else 'L'}{f(x + math.cos(a) * rr)} {f(y + math.sin(a) * rr)}")
    return f'<path d="{"".join(p)}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"/>'


def vine(x0, x1, y, c, leaf):
    o = []
    p = [f"M{x0} {y}"]
    for x in frange(x0, x1 - 40, 40):
        p.append(f"q10 -14 20 0t20 0")
    o.append(f'<path d="{"".join(p)}" fill="none" stroke="{c}" stroke-width="2"/>')
    for i, x in enumerate(frange(x0 + 10, x1 - 30, 40)):
        dy = -12 if i % 2 == 0 else 12
        o.append(f'<ellipse cx="{f(x)}" cy="{f(y+dy)}" rx="6" ry="3" fill="{leaf}" stroke="{c}" stroke-width="1" transform="rotate({-30 if dy<0 else 30} {f(x)} {f(y+dy)})"/>')
    return "".join(o)


def tri_band(x0, x1, y, h, c1, c2):
    o = []
    for i, x in enumerate(frange(x0, x1, h)):
        o.append(f'<path d="M{f(x)} {f(y+h/2)}l{h/2} {-h}l{h/2} {h}z" fill="{c1 if i%2==0 else c2}"/>')
    return "".join(o)


def kolam_grid(x0, y0, cols, rows, gap, c):
    o = []
    for i in range(cols):
        for j in range(rows):
            o.append(f'<circle cx="{x0+i*gap}" cy="{y0+j*gap}" r="1.8" fill="{c}"/>')
    # loops around dots
    for i in range(cols - 1):
        for j in range(rows - 1):
            cx, cy = x0 + i * gap + gap / 2, y0 + j * gap + gap / 2
            if (i + j) % 2 == 0:
                o.append(f'<path d="M{f(cx-gap/2)} {f(cy)}Q{f(cx)} {f(cy-gap*.9)} {f(cx+gap/2)} {f(cy)}Q{f(cx)} {f(cy+gap*.9)} {f(cx-gap/2)} {f(cy)}z" fill="none" stroke="{c}" stroke-width="1.6"/>')
    return "".join(o)


# ---------------------------------------------------------------- frames per tradition
def frame(style, w, h):
    o = []
    if style in ("warli", "aipan"):
        bg = RED if style == "warli" else "#8C2F2A"
        o.append(f'<rect width="{w}" height="{h}" fill="{bg}"/>')
        o.append(f'<rect x="6" y="6" width="{w-12}" height="{h-12}" fill="none" stroke="{CRM}" stroke-width="1.4" stroke-dasharray="2 4" opacity=".8"/>')
    elif style == "gond":
        o.append(f'<rect width="{w}" height="{h}" fill="{CRM}"/>')
        o.append(f'<rect x="7" y="7" width="{w-14}" height="{h-14}" fill="none" stroke="{IND}" stroke-width="2"/>')
        o.append(dot_row(14, w - 14, 14, 8, 1.6, IND))
        o.append(dot_row(14, w - 14, h - 14, 8, 1.6, IND))
    elif style == "bhil":
        o.append(f'<rect width="{w}" height="{h}" fill="{TUR}"/>')
        o.append(f'<rect width="{w}" height="{h}" fill="url(#dots)" opacity=".7"/>')
        for k, c in enumerate((RED, IND, CRM)):
            o.append(dot_row(10, w - 10, 10 + k * 6, 6, 1.7, c))
            o.append(dot_row(10, w - 10, h - 10 - k * 6, 6, 1.7, c))
    elif style == "madhubani":
        o.append(f'<rect width="{w}" height="{h}" fill="{CRM}"/>')
        o.append(f'<rect x="5" y="5" width="{w-10}" height="{h-10}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
        o.append(f'<rect x="13" y="13" width="{w-26}" height="{h-26}" fill="none" stroke="{INK}" stroke-width="1.2"/>')
        o.append(f'<rect x="6" y="6" width="{w-12}" height="6" fill="url(#madhu)"/><rect x="6" y="{h-12}" width="{w-12}" height="6" fill="url(#madhu)"/>')
    elif style == "patta":
        o.append(f'<rect width="{w}" height="{h}" fill="{RED}"/>')
        o.append(petal_band(0, w, 9, 14, TUR, IND))
        o.append(petal_band(0, w, h - 9, 14, TUR, IND))
        o.append(f'<path d="M0 17H{w}M0 {h-17}H{w}" stroke="{INK}" stroke-width="2"/>')
    elif style == "phulkari":
        o.append(f'<rect width="{w}" height="{h}" fill="#7A1F24"/>')
        o.append(diamond_band(0, w, 14, 8, TUR, ORG))
        o.append(diamond_band(0, w, h - 14, 8, TUR, ORG))
    elif style == "naga":
        o.append(f'<rect width="{w}" height="{h}" fill="{INK}"/>')
        for k, c in enumerate((RED, CRM, RED, TUR)):
            o.append(f'<rect y="{6+k*5}" width="{w}" height="3" fill="{c}"/><rect y="{h-9-k*5}" width="{w}" height="3" fill="{c}"/>')
    elif style == "manipuri":
        o.append(f'<rect width="{w}" height="{h}" fill="{IND}"/>')
        o.append(tri_band(0, w, 12, 12, RED, CRM))
        o.append(tri_band(0, w, h - 12, 12, RED, CRM))
    elif style == "kalamkari":
        o.append(f'<rect width="{w}" height="{h}" fill="{CRM_D}"/>')
        o.append(vine(0, w + 40, 16, "#3B2416", "#B5532E"))
        o.append(vine(0, w + 40, h - 16, "#3B2416", GRN))
    elif style == "sohrai":
        o.append(f'<rect width="{w}" height="{h}" fill="#7B4A2E"/>')
        o.append(zigzag(0, w, 18, 8, 8, CRM, 1.8))
        o.append(zigzag(0, w, h - 10, 8, 8, CRM, 1.8))
    elif style == "kerala":
        o.append(f'<rect width="{w}" height="{h}" fill="#1E3B2A"/>')
        o.append(f'<rect x="6" y="6" width="{w-12}" height="{h-12}" fill="none" stroke="{TUR}" stroke-width="3"/>')
        o.append(f'<rect x="12" y="12" width="{w-24}" height="{h-24}" fill="none" stroke="{RED}" stroke-width="1.5"/>')
    elif style == "kolam":
        o.append(f'<rect width="{w}" height="{h}" fill="{RED_D}"/>')
    return "".join(o)


def ground(style, w, y):
    c = {"warli": CRM, "aipan": CRM, "gond": IND, "bhil": INK, "madhubani": INK, "patta": INK,
         "phulkari": TUR, "naga": CRM, "manipuri": CRM, "kalamkari": "#3B2416", "sohrai": CRM,
         "kerala": TUR, "kolam": CRM}[style]
    return f'<path d="M20 {y}H{w-20}" stroke="{c}" stroke-width="2" stroke-linecap="round" opacity=".85"/>'


# ---------------------------------------------------------------- sport icons (200x200)
ICONS = [
    ("sport-kabaddi", "warli", "Kabaddi, Warli style (Maharashtra)",
     lambda: [warli_sun(160, 44, 10), figure("raid", 74, 168, 1.35, False, "warli")]),
    ("sport-khokho", "sohrai", "Kho-kho, Sohrai style (Jharkhand)",
     lambda: [figure("khosit", 52, 168, 1.05, False, "sohrai"), figure("sprint", 136, 168, 1.25, False, "sohrai")]),
    ("sport-wrestling", "phulkari", "Wrestling, Phulkari style (Punjab)",
     lambda: [figure("wrestle", 62, 168, 1.2, False, "phulkari"), figure("wrestle", 138, 168, 1.2, True, "phulkari")]),
    ("sport-archery", "gond", "Archery, Gond style (Madhya Pradesh)",
     lambda: [gond_leaf(170, 160, 1.1, 10), gond_leaf(28, 160, .9, -15), figure("archer", 80, 168, 1.35, False, "gond", ("bow",))]),
    ("sport-hockey", "patta", "Hockey, Pattachitra style (Odisha)",
     lambda: [figure("hockey", 74, 166, 1.35, False, "patta", ("stick",))]),
    ("sport-athletics", "kerala", "Athletics, Kerala mural style",
     lambda: [figure("sprint", 98, 168, 1.45, False, "kerala")]),
    ("sport-boxing", "manipuri", "Boxing, Manipuri textile style",
     lambda: [figure("punch", 88, 166, 1.4, False, "manipuri", ("gloves",))]),
    ("sport-mallakhamb", "bhil", "Mallakhamb, Bhil style (Madhya Pradesh)",
     lambda: [f'<path d="M86 172V40" stroke="{INK}" stroke-width="9" stroke-linecap="round"/><path d="M86 52V40" stroke="{RED}" stroke-width="9" stroke-linecap="round"/><path d="M70 172h32" stroke="{INK}" stroke-width="3"/>',
              figure("malla", 100, 140, 1.25, False, "bhil")]),
    ("sport-para", "madhubani", "Para-athletics, Madhubani style (Bihar)",
     lambda: [fish(40, 44, .9, TUR), fish(160, 44, .9, TUR, True), figure("seated", 86, 150, 1.25, False, "madhubani", ("wheelchair",))]),
]

for name, style, title, body in ICONS:
    b = frame(style, 200, 200) + ground(style, 200, 170) + "".join(body())
    save(name, 200, 200, b, title)


# ---------------------------------------------------------------- hero mosaic panels (300x300)
def panel(name, style, title, parts):
    save(name, 300, 300, frame(style, 300, 300) + ground(style, 300, 252) + "".join(parts), title)


panel("hero-phulkari", "phulkari", "Two wrestlers in a Phulkari-inspired panel (North India)",
      [diamond_band(20, 280, 60, 6, "#9C2A30", "#B8402F"),
       figure("wrestle", 92, 250, 1.75, False, "phulkari"), figure("wrestle", 208, 250, 1.75, True, "phulkari")])
panel("hero-warli", "warli", "A kabaddi raid in a Warli-inspired panel (West India)",
      [warli_sun(250, 56, 12), warli_tree(40, 252, 90),
       f'<path d="M165 252V150" stroke="{CRM}" stroke-width="1.6" stroke-dasharray="4 4"/>',
       figure("raid", 104, 250, 1.35, False, "warli"),
       figure("defend", 210, 250, 1.1, True, "warli"), figure("defend", 256, 250, 1.1, True, "warli")])
panel("hero-gond", "gond", "An archer in a Gond-inspired panel (Central India)",
      [gond_leaf(258, 250, 1.6, 8), gond_leaf(232, 250, 1.2, -12, "#3F7A4C"), gond_leaf(30, 250, 1.3, -10),
       f'<circle cx="250" cy="80" r="14" fill="none" stroke="{RED}" stroke-width="3"/><circle cx="250" cy="80" r="5" fill="{RED}"/>',
       figure("archer", 110, 250, 1.9, False, "gond", ("bow",))])
panel("hero-patta", "patta", "Hockey players in a Pattachitra-inspired panel (East India)",
      [figure("hockey", 90, 250, 1.75, False, "patta", ("stick",)),
       figure("run", 220, 250, 1.4, True, "patta")])
panel("hero-naga", "naga", "Boxers in a Naga textile-inspired panel (North-East India)",
      [figure("punch", 92, 250, 1.7, False, "naga", ("gloves",)), figure("guard", 222, 250, 1.7, True, "naga", ("gloves",))])
panel("hero-kalamkari", "kalamkari", "Kalaripayattu in a Kalamkari-inspired panel (South India)",
      [spiral(60, 90, 22, "#3B2416"), spiral(246, 96, 18, "#B5532E"),
       figure("kalari", 110, 250, 1.75, False, "kalamkari"), figure("kick", 214, 250, 1.6, True, "kalamkari")])


# ---------------------------------------------------------------- page illustrations
# Athletes: wide Warli scene
parts = [frame("warli", 800, 330), ground("warli", 800, 300), warli_sun(700, 64, 18), warli_tree(70, 300, 150), warli_tree(762, 300, 120),
         f'<path d="M410 300V150" stroke="{CRM}" stroke-width="2" stroke-dasharray="5 5"/>',
         figure("raid", 330, 298, 1.9, False, "warli")]
for i, x in enumerate((490, 555, 620, 685)):
    parts.append(figure("defend", x, 298, 1.6, True, "warli"))
for i, x in enumerate((150, 195, 240)):
    parts.append(figure("cheer", x, 298, 1.2, False, "warli"))
save("athletes-warli", 800, 330, "".join(parts), "Warli-inspired scene of a kabaddi raid with teammates cheering")

# Bhima: Kalamkari
parts = [frame("kalamkari", 420, 420), ground("kalamkari", 420, 360),
         spiral(70, 90, 26, "#3B2416"), spiral(350, 90, 26, "#B5532E"),
         figure("wrestle", 160, 358, 2.3, False, "kalamkari", ("crown",)),
         figure("wrestle", 290, 358, 2.2, True, "kalamkari"),
         # mace (gada) resting on ground
         f'<path d="M48 358L92 270" stroke="#3B2416" stroke-width="5" stroke-linecap="round"/><circle cx="96" cy="262" r="16" fill="{TUR}" stroke="#3B2416" stroke-width="2.4"/><circle cx="96" cy="262" r="6" fill="#B5532E"/>']
save("bhima-kalamkari", 420, 420, "".join(parts), "Kalamkari-inspired illustration of Bhima wrestling, his mace resting beside him")

# Support: Madhubani band 1200x300
parts = [frame("madhubani", 1200, 300), ground("madhubani", 1200, 250)]
for x in range(60, 1200, 220):
    parts.append(fish(x, 52, 1.1, TUR if (x // 220) % 2 == 0 else "#6FA8C8", (x // 220) % 2 == 1))
parts += [figure("seated", 420, 232, 1.7, False, "madhubani", ("wheelchair",)),
          figure("sprint", 640, 248, 1.8, False, "madhubani")]
for x in (170, 230, 290, 830, 890, 950, 1010):
    parts.append(figure("cheer", x, 248, 1.25, x > 700, "madhubani"))
save("support-madhubani", 1200, 300, "".join(parts), "Madhubani-inspired band: a wheelchair racer and a sprinter, with a crowd cheering them on")

# CSR: Gond tree of life 640x560
parts = [frame("gond", 640, 560), ground("gond", 640, 520)]
trunk = f'<path d="M300 520C304 440 290 380 312 320C330 270 318 230 320 200L340 200C342 240 352 280 336 330C320 380 340 440 346 520Z" fill="url(#gond)" stroke="{INK}" stroke-width="2"/>'
branches = "".join(
    f'<path d="M{a}" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/><path d="M{a}" fill="none" stroke="#6B4A2E" stroke-width="6" stroke-linecap="round"/>'
    for a in ("320 300C260 280 200 260 130 270", "330 260C390 240 450 230 520 240", "324 220C290 180 250 150 190 140", "336 210C370 170 410 140 470 130", "330 200C330 160 330 120 330 80"))
parts += [trunk, branches]
for (x, y, s, r) in [(130, 262, 1.2, -60), (150, 250, 1, -20), (190, 132, 1.2, -40), (210, 128, 1, 10), (470, 122, 1.2, 30), (450, 120, 1, -10),
                     (520, 232, 1.2, 50), (500, 225, 1, 20), (330, 72, 1.3, 0), (310, 80, 1, -30), (350, 80, 1, 30), (260, 270, 1, -40), (400, 236, 1, 30),
                     (250, 160, 1, -20), (420, 150, 1, 20)]:
    parts.append(gond_leaf(x, y, s, r, GRN if int(x) % 3 else "#3F7A4C"))
parts += [figure("archer", 160, 262, .9, False, "gond", ("bow",)),
          figure("cheer", 500, 232, .9, False, "gond"),
          figure("run", 220, 136, .85, False, "gond"),
          figure("lift", 440, 126, .85, False, "gond", ("bar",)),
                    figure("raid", 120, 516, 1.3, False, "gond"), figure("punch", 520, 516, 1.3, True, "gond", ("gloves",))]
save("csr-gond-tree", 640, 560, "".join(parts), "Gond-inspired tree of life with athletes of many sports on its branches")

# Experts: Manipuri/Naga 640x420
parts = [frame("manipuri", 640, 420), ground("manipuri", 640, 360),
         figure("guard", 170, 358, 2.1, False, "naga", ("gloves",)),
         figure("lift", 340, 358, 2.1, False, "manipuri", ("bar",)),
         figure("coach", 500, 358, 2.0, True, "manipuri", ("clipboard",))]
save("experts-ne", 640, 420, "".join(parts), "North-East textile-inspired illustration of a boxer, a weightlifter and their coach")

# Verify: Pattachitra Arjuna 1200x320
parts = [frame("patta", 1200, 320), ground("patta", 1200, 280),
         # tree with bird
         f'<path d="M980 280C986 220 970 170 990 110" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>',
         f'<path d="M990 110C1030 90 1070 96 1100 80M988 140C950 120 920 120 890 110" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>']
for (x, y) in [(1100, 76), (890, 106), (1040, 92), (940, 116), (1000, 96)]:
    parts.append(f'<ellipse cx="{x}" cy="{y}" rx="22" ry="11" fill="{GRN}" stroke="{INK}" stroke-width="1.4"/>')
parts.append(f'<g transform="translate(1060 84)"><path d="M-14 0q14-14 28 0q-14 6-28 0z" fill="{TUR}" stroke="{INK}" stroke-width="1.4"/><path d="M14 -2l8 -3-6 6z" fill="{RED}" stroke="{INK}" stroke-width="1"/><circle cx="8" cy="-3" r="3.4" fill="{CRM}" stroke="{INK}" stroke-width="1"/><circle cx="8.5" cy="-3" r="1.4" fill="{INK}"/></g>')
parts.append(f'<circle cx="1068" cy="81" r="12" fill="none" stroke="{CRM}" stroke-width="1.4" stroke-dasharray="3 3"/>')
parts.append(f'<path d="M420 250L1050 88" stroke="{CRM}" stroke-width="1" stroke-dasharray="2 8" opacity=".7"/>')
parts.append(figure("archer_up", 380, 278, 2.4, False, "patta", ("bow", "crown")))
for x in (140, 200):
    parts.append(figure("stand", x, 278, 1.5, False, "patta"))
parts.append(figure("coach", 70, 278, 1.6, False, "patta", ("crown",)))
save("verify-arjuna", 1200, 320, "".join(parts), "Pattachitra-inspired illustration of Arjuna aiming at the bird's eye as his teacher and fellow students watch")

# About: Bhil Eklavya 640x420
parts = [frame("bhil", 640, 420), ground("bhil", 640, 360)]
for (x, h) in [(80, 230), (560, 260), (500, 170)]:
    parts.append(f'<path d="M{x} 360V{360-h*.55}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>')
    parts.append(f'<ellipse cx="{x}" cy="{360-h*.7}" rx="{h*.26}" ry="{h*.3}" fill="url(#bhil)" stroke="{INK}" stroke-width="2"/>')
parts.append(f'<circle cx="430" cy="150" r="18" fill="none" stroke="{INK}" stroke-width="3"/><circle cx="430" cy="150" r="9" fill="none" stroke="{RED}" stroke-width="3"/><circle cx="430" cy="150" r="3" fill="{INK}"/>')
parts.append(figure("archer", 250, 358, 2.3, False, "bhil", ("bow", "feather")))
save("about-eklavya", 640, 420, "".join(parts), "Bhil dot-art-inspired illustration of Eklavya practising archery alone in the forest")

# 404: Kolam
parts = [frame("kolam", 480, 260), kolam_grid(60, 50, 9, 5, 34, CRM),
         f'<circle cx="400" cy="214" r="10" fill="{TUR}"/><path d="M362 200q16 -6 28 6" fill="none" stroke="{TUR}" stroke-width="2" stroke-dasharray="3 4"/>']
save("kolam-404", 480, 260, "".join(parts), "Kolam pattern with a ball rolling off its edge")

# Footer border tile (repeat-x) 360x28
parts = [f'<rect width="360" height="28" fill="{IND}"/>',
         diamond_band(4, 50, 14, 6, TUR, ORG),
         warli_sun(70, 14, 4),
         dot_row(90, 130, 14, 7, 2, CRM), fish(152, 14, .6, TUR),
         tri_band(176, 226, 14, 9, RED, CRM),
         f'<g transform="translate(250 14)">' + spiral(0, 0, 8, TUR_L, 1.4) + "</g>",
         kolam_grid(272, 6, 4, 3, 8, CRM),
         dot_row(310, 352, 14, 7, 2, TUR)]
save("border-tile", 360, 28, "".join(parts), "Decorative border of motifs from across India")

# Logo mark 64x64
logo = (f'<circle cx="32" cy="32" r="30" fill="{RED}"/><circle cx="32" cy="32" r="26" fill="none" stroke="{TUR}" stroke-width="1.6" stroke-dasharray="2 3"/>'
        + figure("sprint", 30, 52, .62, False, "warli"))
save("logo-mark", 64, 64, logo, "Khel")
print("ok")

# ---------------------------------------------------------------- Aipan (Uttarakhand): thank-you
def aipan_lotus(cx, cy, r, c="#FFF8EC"):
    o = [f'<circle cx="{cx}" cy="{cy}" r="{r*.22}" fill="none" stroke="{c}" stroke-width="2"/>']
    for i in range(8):
        a = i * math.pi / 4
        x, y = cx + math.cos(a) * r * .55, cy + math.sin(a) * r * .55
        o.append(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(r*.3)}" ry="{f(r*.12)}" fill="none" stroke="{c}" stroke-width="2" transform="rotate({i*45} {f(x)} {f(y)})"/>')
    for i in range(24):
        a = i * math.pi / 12
        o.append(f'<circle cx="{f(cx+math.cos(a)*r)}" cy="{f(cy+math.sin(a)*r)}" r="1.8" fill="{c}"/>')
    return "".join(o)

parts = [frame("aipan", 480, 260), aipan_lotus(240, 96, 58),
         dot_row(20, 460, 24, 10, 1.8, "#FFF8EC"), dot_row(20, 460, 236, 10, 1.8, "#FFF8EC"),
         ground("aipan", 480, 218)]
for x in (70, 120, 360, 410):
    parts.append(figure("cheer", x, 216, .95, x > 240, "aipan"))
save("thanks-aipan", 480, 260, "".join(parts), "Aipan-inspired lotus with figures cheering")

# ---------------------------------------------------------------- Pithora (Gujarat): raise a concern
def pithora_horse(x, y, s, body, flip=False):
    sx = -s if flip else s
    return (f'<g transform="translate({f(x)},{f(y)}) scale({f(sx)},{f(s)})">'
            f'<path d="M-40 0V-30M-28 0V-30M24 0V-30M36 0V-30" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M-50 -36Q-52 -66 -20 -66H24Q42 -66 44 -42Q42 -30 28 -30H-40Q-50 -30 -50 -36Z" fill="{body}" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>'
            f'<path d="M20 -62L38 -100L54 -96L44 -56Z" fill="{body}" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>'
            f'<path d="M38 -104Q62 -108 78 -88Q77 -79 67 -81Q56 -89 44 -88Z" fill="{body}" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>'
            f'<path d="M42 -104l2 -11l7 9" fill="{body}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="M36 -98l-6 4l4 4l-6 4l4 4l-6 4l4 4l-6 4" fill="none" stroke="{RED}" stroke-width="2.4" stroke-linejoin="round"/>'
            f'<path d="M-50 -50q-18 4 -20 30" fill="none" stroke="{INK}" stroke-width="3.4" stroke-linecap="round"/>'
            f'<circle cx="54" cy="-97" r="2.4" fill="{INK}"/>'
            + "".join(f'<circle cx="{-34+i*12}" cy="-48" r="3.4" fill="{c}" stroke="{INK}" stroke-width=".8"/>' for i, c in enumerate((TUR, RED, "#6FA8C8", GRN, TUR, PNK)))
            + f'<path d="M-40 -62h60" stroke="{RED}" stroke-width="2" stroke-dasharray="4 3"/></g>')

parts = [f'<rect width="480" height="260" fill="#FFFDF6"/>',
         f'<rect x="8" y="8" width="464" height="244" fill="none" stroke="{INK}" stroke-width="2"/>',
         tri_band(8, 472, 20, 10, RED, TUR), tri_band(8, 472, 240, 10, IND, GRN),
         pithora_horse(150, 220, 1.05, TUR), pithora_horse(340, 220, 1.05, "#6FA8C8", True),
         f'<g transform="translate(240 70)">{aipan_lotus(0, 0, 20, RED)}</g>']
save("concern-pithora", 480, 260, "".join(parts), "Pithora-inspired pair of horses standing guard")
print("extra ok")
