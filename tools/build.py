"""Static site builder for Back an Athlete: wraps page bodies in the shared layout.
Usage: python3 tools/build.py   (reads src/, writes site/)"""
import os, re, shutil, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC, OUT = os.path.join(ROOT, "src"), os.path.join(ROOT, "site")

# Free Unsplash photos, hotlinked (allowed by the Unsplash licence). Swap ids here to change a photo everywhere.
PHOTOS = {
    "track": ("1601400457112-2bf137c7f5d7", "Runners in red and blue jerseys racing on a track", "Rosario Fernandes", "Athletics"),
    "wrestling": ("1771238113635-1f062e3845f9", "Two wrestlers grappling in a dusty arena", "Anand Godini", "Wrestling"),
    "hockey": ("1764967116421-342cb89025bf", "Young hockey player holding a stick on a grass field", "Arjun Baroi", "Hockey"),
    "boxing": ("1560330947-5a667c83ab23", "Boxers sparring in the ring", "Amit Chivilkar", "Boxing"),
    "swim": ("1784619850974-6876841f12c4", "Swimmer in cap and goggles in the pool", "Bharat Vishawakarma", "Swimming"),
    "football": ("1780548545759-434981c7c46e", "Footballers in action on a green field", "jebin ephrimraj", "Football"),
    "mat": ("1771909720952-3f6aea71ab4e", "Indoor stadium with a wrestling mat", "ARTO SURAJ", "Wrestling"),
    "hoops": ("1698882161709-1200b7cb730b", "Young woman holding a basketball", "Bandan Mohammed", "Basketball"),
    "gloves": ("1681203888755-bd61fe3558eb", "Boxer in gloves ready to train", "Rajat Kashyap", "Boxing"),
}


def photo(m):
    key, cls, tag = m.group(1), (m.group(2) or ""), (m.group(3) or "")
    pid, alt, who, sport = PHOTOS[key]
    src = f"https://images.unsplash.com/photo-{pid}?auto=format&fit=crop&w=1100&q=70"
    t = f'<span class="tagline">{html.escape(tag)}</span>' if tag else ""
    return (f'<div class="photo {cls}" data-sport="{sport}"><img src="{src}" alt="{html.escape(alt)}" loading="lazy" '
            f'referrerpolicy="no-referrer">{t}</div>')


CREDITS = ", ".join(sorted({v[2] for v in PHOTOS.values()}))

NAV = [("campaigns", "campaigns.html", "Browse athletes"), ("athletes", "athletes.html", "For athletes"),
       ("donors", "donors.html", "For donors"), ("how", "how-it-works.html", "How it works"), ("about", "about.html", "About")]

LANGS = [("", "English"), ("hi", "हिन्दी"), ("bn", "বাংলা"), ("te", "తెలుగు"), ("mr", "मराठी"), ("ta", "தமிழ்"), ("ur", "اردو"),
         ("gu", "ગુજરાતી"), ("kn", "ಕನ್ನಡ"), ("ml", "മലയാളം"), ("pa", "ਪੰਜਾਬੀ"), ("or", "ଓଡ଼ିଆ"), ("as", "অসমীয়া")]

WA = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3a9 9 0 0 0-7.8 13.5L3 21l4.6-1.2A9 9 0 1 0 12 3z" fill="none" '
      'stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M8.5 9.5c.3 2.6 3 5.4 6 6" fill="none" stroke="currentColor" '
      'stroke-width="2" stroke-linecap="round"/></svg>')

LAYOUT = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#FF5A1F">
<link rel="icon" href="assets/img/logo.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@75..100,500..900&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="preview-bar" role="note"><b>Preview.</b> The pilot opens on 1 January 2027. Campaigns shown are examples.</div>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="Back an Athlete home"><img src="assets/img/logo.svg" alt="" width="38" height="38"><b>Back<span>an</span>Athlete</b></a>
    <nav class="nav" id="site-nav" aria-label="Main">
{nav}
    </nav>
    <div class="header-actions">
      <label class="lang"><span class="sr">Language</span><select id="lang" aria-label="Translate this page">{langs}</select></label>
      <a class="btn btn-acc btn-sm" href="campaigns.html">Back an athlete</a>
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="Menu"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg></button>
    </div>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div class="foot-brand"><b>Back<span>an</span>Athlete</b><p>No athlete should have to fund their dream alone. Donations are received by our registered NGO partner, which issues receipts and pays for each athlete's approved needs.</p></div>
      <div><h3>Athletes</h3><ul><li><a href="athletes.html">Who can apply</a></li><li><a href="athletes.html#check">Check eligibility</a></li><li><a href="athletes.html#documents">Documents</a></li><li><a href="safeguarding.html">Safeguarding</a></li></ul></div>
      <div><h3>Donors</h3><ul><li><a href="campaigns.html">Browse athletes</a></li><li><a href="donors.html">How giving works</a></li><li><a href="how-it-works.html#money">Where the money goes</a></li><li><a href="report.html">Report a fake fundraiser</a></li></ul></div>
      <div><h3>Contact</h3><ul><li>Email: <a data-email href="#">listed at launch</a></li><li><a href="#" data-wa>WhatsApp</a></li><li><a href="about.html">About us</a></li><li><a href="privacy.html">Privacy</a> · <a href="terms.html">Terms</a></li></ul></div>
    </div>
    <div class="foot-legal"><span>© <span data-year>2026</span> Back an Athlete. Photos from Unsplash ({credits}), used to illustrate sport in India; they don't show athletes on our programme.</span><span>We never ask athletes for money.</span></div>
  </div>
</footer>
<div class="action-bar"><a class="btn btn-line" href="{a2_href}">{a2}</a><a class="btn btn-acc" href="{a1_href}">{a1}</a></div>
<dialog id="soon" aria-labelledby="soon-t"><h3 id="soon-t">Opening soon</h3><p></p><button class="btn btn-acc" type="button" data-close>OK</button></dialog>
{scripts}
</body>
</html>
"""


def parse(text):
    meta, body = text.split("\n---\n", 1)
    return {k.strip(): v.strip() for k, v in (l.split(":", 1) for l in meta.strip().splitlines())}, body


def build():
    os.makedirs(OUT, exist_ok=True)
    for name in os.listdir(OUT):
        p = os.path.join(OUT, name)
        if name != "assets":
            os.remove(p) if os.path.isfile(p) else shutil.rmtree(p)
    for sub in ("css", "js"):
        dst = os.path.join(OUT, "assets", sub)
        shutil.rmtree(dst, ignore_errors=True)
        shutil.copytree(os.path.join(SRC, "assets", sub), dst)
    langs = "".join(f'<option value="{c}"{" lang=" + c if c else ""}>{n}</option>' for c, n in LANGS)
    pages = sorted(os.listdir(os.path.join(SRC, "pages")))
    for fn in pages:
        m, body = parse(open(os.path.join(SRC, "pages", fn), encoding="utf-8").read())
        nav = "\n".join(f'      <a href="{h}"{" aria-current=page" if k == m.get("nav") else ""}>{l}</a>' for k, h, l in NAV)
        body = re.sub(r"\[\[photo (\w+)(?: ([\w -]+?))?(?: \|(.+?))?\]\]", photo, body.strip())
        scripts = ('<script src="assets/js/campaigns.js"></script>\n' if m.get("data") == "yes" else "") + '<script src="assets/js/site.js"></script>'
        a1 = m.get("a1", "Back an athlete|campaigns.html").split("|")
        a2 = m.get("a2", "Apply|athletes.html#check").split("|")
        page = LAYOUT.format(title=html.escape(m["title"]), desc=html.escape(m["desc"]), nav=nav, langs=langs, body=body,
                             credits=CREDITS, scripts=scripts, a1=a1[0], a1_href=a1[1], a2=a2[0], a2_href=a2[1])
        if m.get("nobar") == "yes":
            page = re.sub(r'<div class="action-bar">.*?</div>\n', "", page)
        open(os.path.join(OUT, fn.replace(".src.html", ".html")), "w", encoding="utf-8").write(page)
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    print("built", len(pages), "pages")


if __name__ == "__main__":
    build()
