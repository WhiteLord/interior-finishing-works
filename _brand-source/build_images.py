"""Builds the site's web images (WebP) from the project folder and the Blender renders.

Usage (from the repo root):
    python -I _brand-source/build_images.py D:/Interior                  # everything
    python -I _brand-source/build_images.py D:/Interior small-bath-top   # only the named images

- Renders made from the Blender file go in _brand-source/renders/ (see README, "Нови рендери").
- Pages of the technical PDFs are rasterised with PyMuPDF.
- Photos are re-encoded without EXIF, so GPS position and phone model never reach the site.
Needs: pip install pillow pymupdf
"""
import io
import sys
from pathlib import Path

import pymupdf
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("D:/Interior")
ONLY = set(sys.argv[2:])
RENDERS = ROOT / "_brand-source" / "renders"
OUT = ROOT / "assets" / "images"

# id: source path. "R:" = _brand-source/renders, otherwise relative to SRC.
RENDER_IMAGES = {
    "kitchen-overview": "Kuhnya_tehnichesko/3D/k01_overview.png",
    "kitchen-north": "Kuhnya_tehnichesko/3D/k02_sever.png",
    "kitchen-east": "Kuhnya_tehnichesko/3D/k03_iztok.png",
    "kitchen-from-living": "Kuhnya_tehnichesko/3D/k05_ot_hola.png",
    "bedroom-bed": "Spalnya_master/3D/s01_leglo.png",
    "bedroom-vanity": "Spalnya_master/3D/s02_toaletka.png",
    "bedroom-closet": "Spalnya_master/3D/s05_dreshnik_agal.png",
    "hall-wardrobe": "Garderob_antre/3D/g02_persp.png",
    "living-sofas": "Blender/renders/v74_living_evening_CAM_Living_Sofas.png",
    "living-dining": "Blender/renders/v74_living_evening_CAM_Dining_v32.png",
    "living-from-door": "Blender/renders/v74_living_evening_CAM_Living_FromDoor.png",
    "living-ceiling": "Blender/renders/v74_living_evening_CAMT_Living_CeilingPersp.png",
    "living-tv-wall": "R:tvwall_oblique.png",
    "bath-shower": "R:bath_1f_from_door.png",
    "bath-vanity": "R:bath_gf_vanity.png",
    "bath-window": "R:bath_1f_from_window.png",
    "laundry": "R:laundry_from_door.png",
    "office": "R:office.png",
    "kids-room": "R:kids_from_door.png",
    "stairs-led": "R:tiles_gf.png",
    # Small bathroom, Blender/Banya-panaira.blend (Cycles)
    "small-bath-entry": "R:small_bath_entry.png",
    "small-bath-vanity": "R:small_bath_vanity.png",
    "small-bath-shower": "R:small_bath_shower.png",
    "small-bath-sink": "R:small_bath_sink.png",
    "small-bath-top": "R:small_bath_top.png",
}

# id: (pdf, page number from 1, crop box in PDF points or None)
PDF_PAGES = {
    "draw-cabinet-exploded": ("Kuhnya_tehnichesko/Kuhnya_shkafove_3D.pdf", 13, None),
    "draw-cabinet-exploded-crop": ("Kuhnya_tehnichesko/Kuhnya_shkafove_3D.pdf", 13, (30, 220, 720, 670)),
    "draw-wardrobe-exploded": ("Garderob_antre/Garderob_antre_3D.pdf", 6, None),
    "draw-tvwall-exploded": ("Hol_tehnichesko/Hol_TV_stena_3D.pdf", 8, None),
    "draw-kitchen-elevation": ("Kuhnya_tehnichesko/Kuhnya_shkafove_3D.pdf", 8, None),
    "draw-tiles-gf": ("Plochki_tehnichesko/Plochki_shema_redene.pdf", 3, None),
    "draw-tiles-room": ("Plochki_tehnichesko/Plochki_shema_redene.pdf", 5, None),
    "draw-stairs-led": ("Stalbishte_tehnichesko/Stalbishte_LED_liniya.pdf", 3, None),
    "draw-closet-light": ("Spalnya_master/Dreshnik_osvetlenie.pdf", 1, None),
}

PHOTOS = {
    "photo-living-shell": "хол/PXL_20261031_113406763.MP.jpg",
    "photo-stairs-shell": "PXL_20261114_091546969.MP.jpg",
    "photo-sketch-kitchen": "хол/kuhnq-concept/долни шкафове.jpg",
    "photo-materials": "хол/kuhnq-concept/PXL_20261114_145423045.jpg",
    "photo-wiring": "koridor-kabeli.jpg",
}


def save(im: Image.Image, name: str, widths=(1600, 800), quality=80):
    if im.mode == "RGBA":  # transparent renders (cut-away views) go on the site's "bone" colour
        im = Image.alpha_composite(Image.new("RGBA", im.size, (235, 228, 216, 255)), im)
    im = im.convert("RGB")
    for w in widths:
        copy = im.copy()
        if copy.width > w:
            copy.thumbnail((w, w * 10), Image.LANCZOS)
        suffix = "" if w == widths[0] else f"-{w}"
        copy.save(OUT / f"{name}{suffix}.webp", "WEBP", quality=quality, method=6)
    print("ok", name, im.size)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, rel in RENDER_IMAGES.items():
        if ONLY and name not in ONLY:
            continue
        path = RENDERS / rel[2:] if rel.startswith("R:") else SRC / rel
        save(Image.open(path), name)
    for name, (pdf, page, clip) in PDF_PAGES.items():
        if ONLY and name not in ONLY:
            continue
        pg = pymupdf.open(SRC / pdf)[page - 1]
        pix = pg.get_pixmap(dpi=170, clip=pymupdf.Rect(*clip) if clip else None)
        save(Image.open(io.BytesIO(pix.tobytes("png"))), name, widths=(1800, 900), quality=86)
    for name, rel in PHOTOS.items():
        if ONLY and name not in ONLY:
            continue
        # exif_transpose applies the rotation; saving without exif= drops all metadata (GPS included).
        im = ImageOps.exif_transpose(Image.open(SRC / rel))
        save(im, name)


if __name__ == "__main__":
    main()
