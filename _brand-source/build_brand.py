"""Favicons and the 1200×630 social preview image. Run from the repo root: python -I _brand-source/build_brand.py"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "assets" / "images"
INK, ACCENT, WHITE = (29, 27, 25), (196, 106, 53), (255, 255, 255)
FONT_BOLD = "C:/Windows/Fonts/seguisb.ttf"
FONT_REG = "C:/Windows/Fonts/segoeui.ttf"

SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="6" fill="#1d1b19"/><rect x="5" y="5" width="10" height="10" rx="1" fill="#fff"/><rect x="17" y="5" width="10" height="10" rx="1" fill="#fff" opacity=".4"/><rect x="5" y="17" width="10" height="10" rx="1" fill="#fff" opacity=".4"/><rect x="17" y="17" width="10" height="10" rx="1" fill="#c46a35"/></svg>"""


def mark(size):
    s = size / 32
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, size - 1, size - 1], radius=6 * s, fill=INK)
    for (x, y, c) in [(5, 5, WHITE + (255,)), (17, 5, WHITE + (100,)), (5, 17, WHITE + (100,)), (17, 17, ACCENT + (255,))]:
        d.rounded_rectangle([x * s, y * s, (x + 10) * s, (y + 10) * s], radius=max(1, s), fill=c)
    return im


# Images used as the social preview of the service pages (`image` of each service in the i18n files).
OG_IMAGES = ["bath-shower", "bedroom-bed", "bath-vanity", "living-tv-wall", "workshop-desks"]


def og_card(name):
    """1200×630 JPEG: the render, a graphite band at the bottom with the mark and the brand."""
    im = Image.open(IMG / f"{name}.webp").convert("RGB")
    scale = max(1200 / im.width, 630 / im.height)
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    left, top = (im.width - 1200) // 2, (im.height - 630) // 2
    im = im.crop((left, top, left + 1200, top + 630)).convert("RGBA")
    band = Image.new("RGBA", (1200, 110), INK + (235,))
    im.alpha_composite(band, (0, 520))
    im.alpha_composite(mark(64), (40, 543))
    d = ImageDraw.Draw(im)
    d.text((124, 538), "МЕРА", font=ImageFont.truetype(FONT_BOLD, 48), fill=WHITE)
    d.text((290, 556), "Първо го виждате. После го правим.", font=ImageFont.truetype(FONT_REG, 30), fill=(220, 212, 202))
    d.rectangle([0, 514, 1200, 520], fill=ACCENT)
    (IMG / "og").mkdir(exist_ok=True)
    im.convert("RGB").save(IMG / "og" / f"{name}.jpg", quality=84, optimize=True, progressive=True)


def main():
    (IMG / "favicon.svg").write_text(SVG, encoding="utf-8")
    mark(32).save(IMG / "favicon-32.png")
    mark(180).save(IMG / "apple-touch-icon.png")

    bg = Image.open(IMG / "kitchen-overview.webp").convert("RGB")
    bg = bg.resize((1200, int(bg.height * 1200 / bg.width)))
    top = (bg.height - 630) // 2
    bg = bg.crop((0, top, 1200, top + 630))
    overlay = Image.new("RGBA", bg.size)
    od = ImageDraw.Draw(overlay)
    for x in range(1200):  # left-to-right fade so the text stays readable
        a = int(max(0, 235 - x * 0.28))
        od.line([(x, 0), (x, 630)], fill=INK + (a,))
    bg = Image.alpha_composite(bg.convert("RGBA"), overlay)
    d = ImageDraw.Draw(bg)
    bg.alpha_composite(mark(96), (70, 70))
    d.text((70, 200), "МЕРА", font=ImageFont.truetype(FONT_BOLD, 120), fill=WHITE)
    d.text((74, 345), "Първо го виждате. После го правим.", font=ImageFont.truetype(FONT_REG, 40), fill=(230, 223, 214))
    d.rectangle([74, 420, 134, 426], fill=ACCENT)
    d.text((74, 450), "Плочки · ламинат · бани · 3D проект", font=ImageFont.truetype(FONT_REG, 32), fill=(200, 192, 182))
    bg.convert("RGB").save(IMG / "social-share.jpg", quality=86, optimize=True, progressive=True)
    for name in OG_IMAGES:
        og_card(name)
    print("ok")


if __name__ == "__main__":
    main()
