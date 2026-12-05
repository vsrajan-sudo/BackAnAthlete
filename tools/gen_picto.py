"""Modern sport pictograms on bright gradients for Back an Athlete (example campaign art + icons)."""
import runpy, os, sys, tempfile
G = runpy.run_path(os.path.join(os.path.dirname(__file__), "gen_art.py"), run_name="lib")  # jointed-figure renderer
figure, STYLES = G["figure"], G["STYLES"]
STYLES["picto"] = dict(kind="solid", torso=(9, 7, 8), fill="#FFFFFF", solid="#FFFFFF", line="#FFFFFF", lw=7)
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

GRAD = {
 "orange": ("#FF5A1F", "#FFB020"), "blue": ("#2457FF", "#22B8F0"), "pink": ("#FF3D7F", "#FF8A3D"),
 "teal": ("#0E9F9A", "#3DD9C5"), "ink": ("#0E1116", "#3A4150"), "green": ("#0E9F6E", "#7BD84A"),
}

def card(name, grad, figs, w=640, h=400, title=""):
    a, b = GRAD[grad]
    lanes = "".join(f'<path d="M{x} {h}L{x+260} 0" stroke="#fff" stroke-opacity=".12" stroke-width="22"/>' for x in range(-300, w, 90))
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{title}"><title>{title}</title>'
           f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs>'
           f'<rect width="{w}" height="{h}" fill="url(#g)"/>{lanes}'
           f'<path d="M0 {h-46}H{w}" stroke="#fff" stroke-opacity=".5" stroke-width="3"/>'
           + "".join(figs) + "</svg>")
    open(os.path.join(OUT, name + ".svg"), "w").write(svg)

P = "picto"
card("ex-para", "orange", [figure("seated", 300, 330, 2.6, False, P, ("wheelchair",))], title="Wheelchair racing pictogram")
card("ex-boxing", "pink", [figure("punch", 300, 352, 2.8, False, P, ("gloves",))], title="Boxing pictogram")
card("ex-wrestling", "blue", [figure("wrestle", 250, 352, 2.5, False, P), figure("wrestle", 400, 352, 2.5, True, P)], title="Wrestling pictogram")
card("ex-athletics", "teal", [figure("sprint", 320, 354, 2.9, False, P)], title="Sprinting pictogram")
card("ex-archery", "ink", [figure("archer", 290, 354, 2.8, False, P, ("bow",)),
     '<circle cx="540" cy="150" r="40" fill="none" stroke="#FFB020" stroke-width="10"/><circle cx="540" cy="150" r="14" fill="#FF5A1F"/>'], title="Archery pictogram")
card("ex-hockey", "green", [figure("hockey", 270, 352, 2.8, False, P, ("stick",))], title="Hockey pictogram")
# small square icons for the "any sport except cricket" strip
for name, grad, f in [("ic-athletics","teal",lambda: figure("sprint",100,176,1.4,False,P)),
                      ("ic-wrestling","blue",lambda: figure("wrestle",80,176,1.25,False,P)+figure("wrestle",126,176,1.25,True,P)),
                      ("ic-boxing","pink",lambda: figure("punch",92,176,1.4,False,P,("gloves",))),
                      ("ic-archery","ink",lambda: figure("archer",84,176,1.4,False,P,("bow",))),
                      ("ic-hockey","green",lambda: figure("hockey",76,174,1.4,False,P,("stick",))),
                      ("ic-para","orange",lambda: figure("seated",90,150,1.3,False,P,("wheelchair",))),
                      ("ic-lifting","blue",lambda: figure("lift",100,176,1.4,False,P,("bar",))),
                      ("ic-football","teal",lambda: figure("kick",100,176,1.35,False,P)),
                      ("ic-kabaddi","orange",lambda: figure("raid",80,176,1.4,False,P))]:
    card(name, grad, [f()], 200, 200, title=name[3:])
# logo mark: a bold upward chevron + runner
logo = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><title>Back an Athlete</title>'
        '<rect width="64" height="64" rx="16" fill="#FF5A1F"/>'
        '<path d="M14 44L32 20L50 44" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
        '<circle cx="32" cy="12" r="0" fill="#fff"/></svg>')
open(os.path.join(OUT, "logo.svg"), "w").write(logo)
print("picto ok")
