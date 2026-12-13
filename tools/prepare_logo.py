"""Makes the website's logo files from the master logo image (brand/logo-source.jpg).
Usage: python3 tools/prepare_logo.py OUT_DIR     (normally docs/assets/img)

Writes, all with transparent backgrounds unless noted:
  logo-full.png        mark, name and tagline (for light backgrounds)
  logo-full-white.png  the same with white lettering (for the navy footer)
  logo-header.png      mark and name, no tagline (the site header)
  logo-mark.png        the A ribbon on its own, square
  favicon-32.png, favicon-192.png, favicon-512.png, favicon.ico, icon-180.png (white background, iPhone)
If the logo changes, replace brand/logo-source.jpg and check the crop numbers in CROP below."""
import os, sys
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "brand", "logo-source.jpg")
CROP = dict(left=101, top=131, right=1211, bottom=487,  # whole logo, with a little margin
            mark_right=517,                          # where the A ribbon ends and the lettering begins
            tagline_top=390)                          # between the bottom of "Athlete" (row 377) and the tagline (row 401)


def white_to_alpha(img):
    """Turn the white paper into transparency while keeping soft edges and true colours."""
    a = np.clip(np.asarray(img.convert("RGB")).astype(np.float32) * 255 / 246, 0, 255)
    alpha = (255 - a).max(axis=2)
    k = np.clip(alpha / 255, 1e-4, 1)[..., None]
    col = np.clip((a - 255 * (1 - k)) / k, 0, 255)
    return Image.fromarray(np.dstack([col, alpha]).astype(np.uint8), "RGBA")


def main(out):
    os.makedirs(out, exist_ok=True)
    c = CROP
    full = white_to_alpha(Image.open(SRC)).crop((c["left"], c["top"], c["right"], c["bottom"]))
    full.save(os.path.join(out, "logo-full.png"))
    arr = np.array(full)
    mx = c["mark_right"] - c["left"]

    head = arr.copy()
    head[c["tagline_top"] - c["top"]:, mx:, :] = 0
    h = Image.fromarray(head, "RGBA")
    h = h.crop(h.getbbox())
    h.resize((round(h.size[0] * 128 / h.size[1]), 128), Image.LANCZOS).save(os.path.join(out, "logo-header.png"))  # 2x the header height

    w = arr.astype(np.float32)
    r, g, b = w[..., 0], w[..., 1], w[..., 2]
    navy = (b > r + 15) & (r < 90) & (g < 110) & (b < 170)
    navy[:, :mx] = False
    w[navy, :3] = 255
    fw = Image.fromarray(w.astype(np.uint8), "RGBA")
    fw.resize((720, round(fw.size[1] * 720 / fw.size[0])), Image.LANCZOS).save(os.path.join(out, "logo-full-white.png"))

    mark = full.crop((0, 0, mx, full.size[1]))
    mark = mark.crop(mark.getbbox())
    s = max(mark.size) + 24
    sq = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    sq.paste(mark, ((s - mark.size[0]) // 2, (s - mark.size[1]) // 2), mark)
    sq.save(os.path.join(out, "logo-mark.png"))
    for n in (32, 192, 512):
        sq.resize((n, n), Image.LANCZOS).save(os.path.join(out, f"favicon-{n}.png"))
    sq.resize((64, 64), Image.LANCZOS).save(os.path.join(out, "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
    icon = Image.new("RGBA", (180, 180), "white")
    m = sq.resize((150, 150), Image.LANCZOS)
    icon.alpha_composite(m, (15, 15))
    icon.convert("RGB").save(os.path.join(out, "icon-180.png"))
    print("logo files written to", out)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "docs", "assets", "img"))
