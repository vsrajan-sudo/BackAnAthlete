"""Static site builder for Back An Athlete: wraps page bodies in the shared layout.
Usage: python3 tools/build.py   (reads src/, writes site/)"""
import os, re, shutil, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC, OUT = os.path.join(ROOT, "src"), os.path.join(ROOT, "site")

# Full address of the live site, used for link previews on WhatsApp and social media. Change it if the site moves.
SITE_URL = "https://vsrajan-sudo.github.io/BackAnAthlete/"

# Pictures, keyed by name. Each starts as an original pen-scribble drawing (tools/gen_scribble.py).
# To use a real photograph instead, save it as docs/assets/img/photos/<name>.jpg (landscape, about 1600 px wide,
# with written permission from anyone shown) and rebuild: the photo then replaces the drawing everywhere.
PHOTOS = {
    "track": ("ex-sprint", "Pen-scribble drawing of two sprinters driving to the line", "Athletics"),
    "athletics": ("ex-athletics", "Pen-scribble drawing of a sprinter mid-stride", "Athletics"),
    "swimming": ("ex-swimming", "Pen-scribble drawing of a swimmer mid-stroke", "Swimming"),
    "badminton": ("ex-badminton", "Pen-scribble drawing of a badminton player reaching for a smash", "Badminton"),
    "lifting": ("ex-lifting", "Pen-scribble drawing of a weightlifter holding the bar overhead", "Weightlifting"),
    "shooting": ("ex-shooting", "Pen-scribble drawing of a shooter aiming at a target", "Shooting"),
    "judo": ("ex-judo", "Pen-scribble drawing of two judoka mid-throw", "Judo"),
    "tabletennis": ("ex-tabletennis", "Pen-scribble drawing of a table tennis player playing a forehand", "Table tennis"),
    "boxing": ("ex-boxing", "Pen-scribble drawing of two boxers mid-bout", "Boxing"),
    "coach": ("ex-coach", "Pen-scribble drawing of a boxer training with her coach", "Boxing"),
    "archery": ("ex-archery", "Pen-scribble drawing of an archer at full draw", "Archery"),
    "wrestling": ("ex-wrestling", "Pen-scribble drawing of two wrestlers locked together", "Wrestling"),
}
# The first-phase sports, in the order the site lists them.
SPORTS = ["athletics", "swimming", "badminton", "lifting", "shooting", "judo", "tabletennis", "boxing"]


def picture(key):
    """Path to a real photo if one has been added, else the drawing."""
    real = os.path.join(ROOT, "docs", "assets", "img", "photos", key + ".jpg")
    return f"assets/img/photos/{key}.jpg" if os.path.exists(real) else f"assets/img/{PHOTOS[key][0]}.webp"


def photo(m):
    key, cls, tag = m.group(1), (m.group(2) or ""), (m.group(3) or "")
    fn, alt, sport = PHOTOS[key]
    t = f'<span class="tagline">{html.escape(tag)}</span>' if tag else ""
    return f'<div class="photo art {cls}" data-sport="{sport}"><img src="{picture(key)}" alt="{html.escape(alt)}" loading="lazy">{t}</div>'


def sports(_m):
    """The grid of first-phase sports."""
    return "\n".join(f'<figure><img src="{picture(k)}" alt="{html.escape(PHOTOS[k][1])}" width="1200" height="900" loading="lazy">'
                     f'<figcaption>{PHOTOS[k][2]}</figcaption></figure>' for k in SPORTS)


def ticker(_m):
    items = "".join(f"<span>{PHOTOS[k][2]}</span>" for k in SPORTS)
    return f'<div class="ticker" aria-hidden="true"><div class="track">{items * 3}</div></div>'


# Official social channels. Their addresses go in BAA_CONFIG.social in src/assets/js/site.js.
CHANNELS = [("instagram", "Instagram"), ("x", "X"), ("youtube", "YouTube")]

NAV = [("athletes", "athletes.html", "For athletes"), ("donors", "donors.html", "For donors"),
       ("how", "how-it-works.html", "How it works"), ("faq", "faq.html", "FAQ"), ("about", "about.html", "About")]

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
<link rel="icon" href="assets/img/favicon.ico" sizes="any">
<link rel="icon" href="assets/img/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="assets/img/icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fira+Sans:ital,wght@0,600;0,700;0,800;0,900;1,600;1,800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">
</head>
<body{body_cls}>
<a class="skip" href="#main">Skip to content</a>
<div class="preview-bar" role="note"><b>Pilot opening soon:</b> <a href="donors.html#waitlist">join the waitlist</a>. Campaigns shown are examples.</div>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html"><img src="assets/img/logo-header.png" alt="Back An Athlete: From Promise to Podium. Home" width="210" height="66"><span class="tag" aria-hidden="true">From Promise to Podium.</span></a>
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
      <div class="foot-brand"><img src="assets/img/logo-full-white.png" alt="Back An Athlete: From Promise to Podium" width="300" height="96" loading="lazy"><p>No athlete should have to fund their dream alone. Donations are received by our registered NGO partner, which issues receipts and pays for each athlete's approved needs.</p></div>
      <div><h3>Athletes</h3><ul><li><a href="athletes.html">Who can apply</a></li><li><a href="eligibility.html">Check eligibility and apply</a></li><li><a href="safeguarding.html">Safeguarding</a></li></ul></div>
      <div><h3>Donors</h3><ul><li><a href="campaigns.html">Back an athlete</a></li><li><a href="donors.html">How giving works</a></li><li><a href="how-it-works.html#money">Where the money goes</a></li><li><a href="terms.html#refunds">Refunds</a></li><li><a href="report.html">Report a fake fundraiser</a></li></ul></div>
      <div><h3>Contact</h3><ul><li>Email: <a data-email href="#">listed at launch</a></li><li><a href="#" data-wa>WhatsApp</a></li>{channels}<li><a href="terms.html#grievances">Complaints and grievances</a></li><li><a href="privacy.html">Privacy</a> · <a href="terms.html">Terms</a></li></ul></div>
    </div>
    <div class="foot-legal"><span>© <span data-year>2026</span> Back An Athlete. Photos (from <a href="terms.html#credits">Unsplash</a>) and drawings are illustrations and don't show athletes on our programme.</span><span>We never ask athletes for money.</span></div>
  </div>
</footer>
<div class="action-bar"><a class="btn btn-line" href="{a2_href}">{a2}</a><a class="btn btn-acc" href="{a1_href}">{a1}</a></div>
<dialog id="soon" aria-labelledby="soon-t"><h3 id="soon-t">Opening soon</h3><p></p><button class="btn btn-acc" type="button" data-close>OK</button></dialog>
{scripts}
</body>
</html>
"""


def team_photo(m):
    """A team member's photo if docs/assets/img/photos/team-<name>.jpg exists, else their initial."""
    key, initial = m.group(1), m.group(2)
    if os.path.exists(os.path.join(ROOT, "docs", "assets", "img", "photos", f"team-{key}.jpg")):
        return f'<div class="avatar"><img src="assets/img/photos/team-{key}.jpg" alt="" loading="lazy"></div>'
    return f'<div class="avatar initial" aria-hidden="true">{initial}</div>'


def channel_links(cls):
    """Links to the official social channels; site.js fills in the addresses from BAA_CONFIG.social."""
    if cls:
        return "".join(f'<a class="{cls}" href="#" data-social="{k}">{n}</a>' for k, n in CHANNELS)
    return "".join(f'<li><a href="#" data-social="{k}">{n}</a></li>' for k, n in CHANNELS)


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
        body = re.sub(r'<div class="avatar" data-photo="(\w+)">(\w)</div>', team_photo, body)
        body = body.replace("[[sports]]", sports(None)).replace("[[ticker]]", ticker(None)).replace("[[channels]]", channel_links("btn btn-line btn-sm"))
        scripts = ('<script src="assets/js/campaigns.js"></script>\n' if m.get("data") == "yes" else "") + '<script src="assets/js/site.js"></script>'
        a1 = m.get("a1", "Back an athlete|campaigns.html").split("|")
        a2 = m.get("a2", "Apply|eligibility.html").split("|")
        bar = m.get("bar") == "yes"
        page = LAYOUT.format(site_url=SITE_URL, body_cls=' class="has-bar"' if bar else "", channels=channel_links(None), title=html.escape(m["title"]), desc=html.escape(m["desc"]), nav=nav, langs=langs, body=body,
                             scripts=scripts, a1=a1[0], a1_href=a1[1], a2=a2[0], a2_href=a2[1])
        if not bar:  # the floating Apply / Back an athlete bar shows on the home page only
            page = re.sub(r'<div class="action-bar">.*?</div>\n', "", page)
        open(os.path.join(OUT, fn.replace(".src.html", ".html")), "w", encoding="utf-8").write(page)
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    print("built", len(pages), "pages")


if __name__ == "__main__":
    build()
