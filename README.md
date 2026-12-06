# Back an Athlete website

A static website that costs ₹0 to run: GitHub Pages hosts it, Tally runs the forms, and wa.me links open WhatsApp.

## Folders
| Folder | What's in it |
|---|---|
| `docs/` | **The live website.** GitHub Pages serves this folder. |
| `src/pages/` | Page content: a short header, then the page body. |
| `src/assets/js/site.js` | **Settings** (`BAA_CONFIG`): WhatsApp, email, Tally links, and the switch that opens donations. |
| `src/assets/js/campaigns.js` | **Campaign data.** All six current entries are examples; replace them with real campaigns. |
| `tools/build.py` | Builds the site and holds the list of Unsplash photos (`PHOTOS`). |

## Go live
1. Settings → Pages → Deploy from a branch → `main`, folder `/docs` → Save.
2. Fill in `BAA_CONFIG` in `docs/assets/js/site.js` (and the copy in `src/`): WhatsApp number, email and Tally links. Then set `preview: false`.
3. When the NGO agreement and payment gateway are ready, set `donationsOpen: true` and `donateUrl`.

## Tally forms (free)
| Key | Form | Redirect after submitting |
|---|---|---|
| `athlete` | Athlete application: eligibility, details, documents upload, guardian consent for under-18s | `thanks-athlete.html` |
| `donor` | Donor waitlist: name, email, phone, sport or state of interest | `thanks-donor.html` |
| `report` | Report fraud or a concern (anonymous allowed) | `thanks-report.html` |

## Editing
```
python3 tools/build.py && rm -rf docs && cp -r site docs
```

## Logo and colours
The logo is drawn as vector files by `tools/gen_logo.py` (`python3 tools/gen_logo.py site/assets/img`):
`logo.svg` (the shield, also the favicon), `logo-full.svg` (shield, name and tagline) and `logo-full-white.svg` (for dark backgrounds).
`og-image.png` is the picture WhatsApp and social media show when someone shares a link; it uses `SITE_URL` in `tools/build.py`, so change that if the site's address changes.
Colours: navy `#0B2257` and orange `#F37A0C`, from the logo. Headlines use Fira Sans, the logo's lettering.

## Artwork
Every athlete picture is an original pen-scribble drawing made by `tools/gen_scribble.py` (`python3 tools/gen_scribble.py site/assets/img`). The watercolour backgrounds come from `tools/gen_expressive.py textures`. Each scene is a short function, so poses and sports are easy to change. Pages pick an image with a `[[photo key |caption]]` tag, using the keys listed in `PHOTOS` in `tools/build.py`.
