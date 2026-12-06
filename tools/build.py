"""Static site builder for Back an Athlete: wraps page bodies in the shared layout.
Usage: python3 tools/build.py   (reads src/, writes site/)"""
import os, re, shutil, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC, OUT = os.path.join(ROOT, "src"), os.path.join(ROOT, "site")

# Full address of the live site, used for link previews on WhatsApp and social media. Change it if the site moves.
SITE_URL = "https://vsrajan-sudo.github.io/BackAnathelete/"

# Original scribble-and-wash illustrations (tools/gen_expressive.py), keyed by name.
PHOTOS = {
    "track": ("ex-sprint", "Chaotic pen-scribble drawing of two sprinters driving to the line", "Athletics"),
    "athletics": ("ex-athletics", "Pen-scribble drawing of a sprinter mid-stride", "Athletics"),
    "wrestling": ("ex-wrestling", "Pen-scribble drawing of two wrestlers locked together", "Wrestling"),
    "boxing": ("ex-boxing", "Pen-scribble drawing of two boxers mid-bout", "Boxing"),
    "hockey": ("ex-hockey", "Pen-scribble drawing of a hockey player driving the ball", "Hockey"),
    "archery": ("ex-archery", "Pen-scribble drawing of an archer at full draw", "Archery"),
    "para": ("ex-para", "Pen-scribble drawing of a wheelchair racer at speed", "Para-athletics"),
    "lifting": ("ex-lifting", "Pen-scribble drawing of a weightlifter holding the bar overhead", "Weightlifting"),
    "football": ("ex-football", "Pen-scribble drawing of a footballer striking the ball", "Football"),
    "coach": ("ex-coach", "Pen-scribble drawing of a boxer training with her coach", "Boxing"),
    "kabaddi": ("ex-kabaddi", "Pen-scribble drawing of a kabaddi raider reaching for the touch", "Kabaddi"),
}


def photo(m):
    key, cls, tag = m.group(1), (m.group(2) or ""), (m.group(3) or "")
    fn, alt, sport = PHOTOS[key]
    t = f'<span class="tagline">{html.escape(tag)}</span>' if tag else ""
    return f'<div class="photo art {cls}" data-sport="{sport}"><img src="assets/img/{fn}.webp" alt="{html.escape(alt)}" loading="lazy">{t}</div>'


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
<meta name="theme-color" content="#0B2257">
<meta property="og:image" content="{site_url}assets/img/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/img/logo.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/img/icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fira+Sans:ital,wght@0,600;0,700;0,800;0,900;1,600;1,800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="preview-bar" role="note"><b>Preview.</b> The pilot opens on 1 January 2027. Campaigns shown are examples.</div>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="BackAnAthlete home"><img src="assets/img/logo.svg" alt="" width="44" height="53"><span class="wm"><b>Back<span>An</span>Athlete</b><small>From Promise to Podium.</small></span></a>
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
      <div class="foot-brand"><img src="assets/img/logo-full-white.svg" alt="BackAnAthlete: From Promise to Podium" width="320" height="91" loading="lazy"><p>No athlete should have to fund their dream alone. Donations are received by our registered NGO partner, which issues receipts and pays for each athlete's approved needs.</p></div>
      <div><h3>Athletes</h3><ul><li><a href="athletes.html">Who can apply</a></li><li><a href="athletes.html#check">Check eligibility</a></li><li><a href="athletes.html#documents">Documents</a></li><li><a href="safeguarding.html">Safeguarding</a></li></ul></div>
      <div><h3>Donors</h3><ul><li><a href="campaigns.html">Browse athletes</a></li><li><a href="donors.html">How giving works</a></li><li><a href="how-it-works.html#money">Where the money goes</a></li><li><a href="report.html">Report a fake fundraiser</a></li></ul></div>
      <div><h3>Contact</h3><ul><li>Email: <a data-email href="#">listed at launch</a></li><li><a href="#" data-wa>WhatsApp</a></li><li><a href="about.html">About us</a></li><li><a href="privacy.html">Privacy</a> · <a href="terms.html">Terms</a></li></ul></div>
    </div>
    <div class="foot-legal"><span>© <span data-year>2026</span> BackAnAthlete. Illustrations are original artworks and don't show athletes on our programme.</span><span>We never ask athletes for money.</span></div>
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
        page = LAYOUT.format(site_url=SITE_URL, title=html.escape(m["title"]), desc=html.escape(m["desc"]), nav=nav, langs=langs, body=body,
                             scripts=scripts, a1=a1[0], a1_href=a1[1], a2=a2[0], a2_href=a2[1])
        if m.get("nobar") == "yes":
            page = re.sub(r'<div class="action-bar">.*?</div>\n', "", page)
        open(os.path.join(OUT, fn.replace(".src.html", ".html")), "w", encoding="utf-8").write(page)
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    print("built", len(pages), "pages")


if __name__ == "__main__":
    build()
