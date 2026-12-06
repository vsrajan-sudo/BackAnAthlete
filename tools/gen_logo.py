"""Draws the BackAnAthlete logo as clean vector files (no fonts needed to display them).
Usage: python3 tools/gen_logo.py OUT_DIR
Writes logo.svg (the shield, also the favicon), logo-full.svg (shield + name + tagline),
logo-full-white.svg (for dark backgrounds) and logo-name.svg (name and tagline only).
The lettering is Fira Sans Bold and SemiBold Italic, turned into outlines."""
import os, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

NAVY, ORANGE, WHITE = "#0B2257", "#F37A0C", "#FFFFFF"
FONTS = "/usr/share/fonts/truetype/google-fonts/ofl/firasans/"


def pair_kerning(font):
    """Collect pair adjustments (x advance of the first glyph) from GPOS PairPos lookups."""
    kern = {}
    if "GPOS" not in font:
        return kern
    for lookup in font["GPOS"].table.LookupList.Lookup:
        for st in lookup.SubTable:
            if lookup.LookupType == 9:
                st = st.ExtSubTable
            if getattr(st, "LookupType", lookup.LookupType) != 2:
                continue
            firsts = st.Coverage.glyphs
            if st.Format == 1:
                for g1, ps in zip(firsts, st.PairSet):
                    for pv in ps.PairValueRecord:
                        v = getattr(pv.Value1, "XAdvance", 0) if pv.Value1 else 0
                        if v:
                            kern.setdefault((g1, pv.SecondGlyph), v)
            elif st.Format == 2:
                c1, c2 = st.ClassDef1.classDefs, st.ClassDef2.classDefs
                for g1 in firsts:
                    row = st.Class1Record[c1.get(g1, 0)]
                    for g2 in font.getGlyphOrder():
                        rec = row.Class2Record[c2.get(g2, 0)]
                        v = getattr(rec.Value1, "XAdvance", 0) if rec.Value1 else 0
                        if v:
                            kern.setdefault((g1, g2), v)
    return kern


class Face:
    def __init__(self, file):
        self.font = TTFont(FONTS + file)
        self.gs = self.font.getGlyphSet()
        self.cmap = self.font.getBestCmap()
        self.upm = self.font["head"].unitsPerEm
        self.kern = pair_kerning(self.font)

    def runs(self, parts, size, x, y, track=0):
        """parts = [(text, colour)]; returns (svg paths, end x)."""
        s = size / self.upm
        out, prev = [], None
        for text, colour in parts:
            d = []
            for ch in text:
                g = self.cmap[ord(ch)]
                if prev:
                    x += self.kern.get((prev, g), 0) * s
                pen = SVGPathPen(self.gs)
                self.gs[g].draw(TransformPen(pen, (s, 0, 0, -s, x, y)))
                d.append(pen.getCommands())
                x += self.gs[g].width * s + track
                prev = g
            out.append(f'<path fill="{colour}" d="{" ".join(d)}"/>')
        return "\n".join(out), x - track


def shield(ox=0, oy=0, rim=NAVY, field=WHITE, ink=NAVY, cid="s"):
    """The shield: rim, white field, orange track wings with lane lines, athlete on a podium. 200 x 240."""
    outer = "M100 6 L190 30 V108 C190 168 152 208 100 234 C48 208 10 168 10 108 V30 Z"
    inner = "M100 22 L175 42 V108 C175 160 142 194 100 216 C58 194 25 160 25 108 V42 Z"
    lanes = "".join(
        f'<path d="M{86 - i*0} {126 + i*7} L25 {110 + i*12}" />' for i in range(1, 4)) + "".join(
        f'<path d="M{114} {126 + i*7} L175 {110 + i*12}" />' for i in range(1, 4))
    return f"""<g transform="translate({ox} {oy})">
<defs><clipPath id="{cid}"><path d="{inner}"/></clipPath></defs>
<path d="{outer}" fill="{rim}"/>
<path d="{inner}" fill="{field}"/>
<g clip-path="url(#{cid})">
  <path d="M25 104 L90 122 L90 164 L25 158 Z M175 104 L110 122 L110 164 L175 158 Z" fill="{ORANGE}"/>
  <g stroke="{field}" stroke-width="3" fill="none">{lanes}</g>
  <path d="M0 192 H66 V168 H134 V192 H200 V240 H0 Z" fill="{ink}"/>
  <path d="M66 176 H134" stroke="{field}" stroke-width="3"/>
</g>
<g fill="{ink}">
  <circle cx="100" cy="62" r="12.5"/>
  <path d="M76 80 Q100 73 124 80 L114 124 Q100 128 86 124 Z"/>
  <path d="M86.5 120 H99 L98.5 168 H85 Z M101 120 H113.5 L115 168 H101.5 Z"/>
</g>
<g stroke="{ink}" stroke-width="12" stroke-linecap="round" fill="none"><path d="M82 86 L70 62 L67 46"/><path d="M118 86 L130 62 L133 46"/></g>
<g fill="{ink}"><circle cx="66.5" cy="42" r="8.5"/><circle cx="133.5" cy="42" r="8.5"/></g>
</g>"""


def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h}" width="{w:.0f}" height="{h}" role="img">'
            f"<title>{title}</title>\n{body}\n</svg>\n")


def main(out):
    os.makedirs(out, exist_ok=True)
    bold, ital = Face("FiraSans-Bold.ttf"), Face("FiraSans-SemiBoldItalic.ttf")

    def name_block(x0, ink, acc, sub):
        name, x1 = bold.runs([("Back", ink), ("An", acc), ("Athlete", ink)], 92, x0, 112, track=-0.6)
        tag, x2 = ital.runs([("From Promise to Podium.", sub)], 37, x0 + 4, 182)
        rule = f'<rect x="{x0 + 2}" y="134" width="{x1 - x0 - 2:.1f}" height="4.5" rx="2" fill="{acc}"/>'
        return name + "\n" + rule + "\n" + tag, max(x1, x2)

    open(os.path.join(out, "logo.svg"), "w").write(svg(200, 240, shield(), "BackAnAthlete"))
    body, x = name_block(232, NAVY, ORANGE, NAVY)
    open(os.path.join(out, "logo-full.svg"), "w").write(svg(x + 6, 240, shield() + body, "BackAnAthlete: From Promise to Podium"))
    body, x = name_block(232, WHITE, ORANGE, WHITE)
    open(os.path.join(out, "logo-full-white.svg"), "w").write(
        svg(x + 6, 240, shield(rim=WHITE, cid="w") + body, "BackAnAthlete: From Promise to Podium"))
    print("logo files written to", out)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "site/assets/img")
