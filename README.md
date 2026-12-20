# interior-finishing-works – МЕРА

Website for МЕРА, interior and finishing works (tiles, laminate, bathrooms) with 3D design before the work starts. Jekyll, published with GitHub Pages (Settings → Pages → Deploy from a branch → `main` / root). Bulgarian (default, `/`) and English (`/en/`). Built the same way as `opfondacia.github.io`.

The content and structure proposal (in Bulgarian) is in [SITE-PLAN.md](SITE-PLAN.md).

## Run locally

```bash
bundle install
bundle exec jekyll serve
```

Then open http://localhost:4567 (Bulgarian) or http://localhost:4567/en/ (English). The port is set in `_config.yml` (`port: 4567`), because Windows reserves 4000 on this machine.

## Where to change what

| What | Where |
| --- | --- |
| Phone, city, service area, hours, email | `business` in `_config.yml` |
| Show/hide the prices block | `show_pricing` in `_config.yml` (`true` / `false`) |
| Example rate, site visit, 3D design price | `pricing` in `_config.yml` |
| Company details (name, EIK, VAT, address) | `company` + `show_company` in `_config.yml` |
| Owner name, years of experience, photo | `owner` in `_config.yml` |
| Social links (Facebook, Instagram, TikTok, YouTube, OLX, Bazar) | `social` in `_config.yml`; empty = hidden |
| Domain | `url` in `_config.yml` (canonical links, sitemap, previews use it) |
| All texts | `_data/i18n/bg.yml` and `_data/i18n/en.yml` (same keys, same order) |
| Services (title, texts, images, drawing) | `services` in the i18n files |
| 3D gallery, drawings, site photos | `_data/gallery.yml` |
| Menu | `_data/navigation.yml` |
| Colours, fonts | variables at the top of `assets/css/style.css` |

`%city%` in a text is replaced with `business.city` (or `city_en` on English pages).

## Structure

| Path | Purpose |
| --- | --- |
| `_layouts/default.html` | `<head>` (title, description, canonical, hreflang, Open Graph), header, footer, mobile call bar |
| `_includes/pages/` | Page bodies: `home`, `design`, `services`, `service`, `projects`, `about`, `contact` |
| `_includes/` | Shared parts: `img.html` (responsive WebP), `pricing.html`, `faq.html`, `cta.html`, `service-cards.html`, JSON-LD (`schema-business.html`, `schema-breadcrumb.html`) |
| `index.html`, `3d-proekt/`, `uslugi/…`, `en/…` | Thin wrappers: front matter (`lang`, `ref`, `permalink`, `section` or `service`) + one include. Pages with the same `ref` are translations of each other |
| `assets/images/` | WebP images (`name.webp` + `name-800.webp`, drawings `name-900.webp`), favicons, `social-share.jpg` |
| `assets/js/site.js` | Menu, before/after slider, cabinet toggle, gallery filters, lightbox |
| `_brand-source/` | Image scripts (not published). `renders/` holds the full-size Blender renders and is git-ignored |
| `.claude/agents/social-growth-strategist.md` | Agent that researches social/classified-ad distribution and writes plans to `marketing/` |

## Images

All web images are produced by scripts, so they can be rebuilt:

```bash
pip install pillow pymupdf
python -I _brand-source/build_images.py D:/Interior   # renders, PDF drawing pages, photos -> assets/images/*.webp
python -I _brand-source/build_brand.py                # favicons + social-share.jpg
```

`build_images.py` lists every image with its source (project folder `D:/Interior`, the PDF and page, or `_brand-source/renders/`). Photos are re-encoded without EXIF, so GPS positions never reach the site.

### New renders from Blender

The renders in `_brand-source/renders/` were made from the saved cameras in `D:/Interior/Blender/Stairs_v02.blend` (EEVEE, 1400×1000), e.g. `CAM_Bath_FromDoor`, `CAM_BathGF_Vanity`, `CAM_Wet_FromDoor`, `CAM_WS_Desks`, `CAM_1F_Office`, `CAM_B2_FromDoor`, `CAM_Tiles_GF`, `CAM_GW_Aerial`, `CAM_TVWall_Oblique`. To add one: render the camera to `_brand-source/renders/<name>.png`, add it to `RENDER_IMAGES` in `build_images.py`, run the script, and add an entry to `_data/gallery.yml`.

### Adding photos of finished jobs

1. Add the photo to `PHOTOS` in `build_images.py` and run it (this strips EXIF/GPS).
2. Add `- { image: <name>, bg: "…", en: "…" }` under `photos:` in `_data/gallery.yml`. As soon as there is one, `/obekti/` shows these instead of the shell-stage photos.
3. Do not show addresses, faces, number plates or documents; ask the client before publishing their home.

## Adding a service

1. Add an entry to `services` in both i18n files (same `key`; `url` per language).
2. Create `uslugi/<slug>/index.html` and `en/services/<slug>/index.html` with front matter `lang`, `ref: svc-<key>`, `permalink`, `service: <key>` and `{% include pages/service.html %}`.

## SEO checklist after going live

- Set `url` in `_config.yml` to the real domain.
- Google Search Console: add the site, submit `/sitemap.xml`.
- Google Business Profile with the same name, phone and city as the site.
- Fill in the TODOs: owner story (`about_page.story`), phone, service area, social links.

## Social growth agent

`.claude/agents/social-growth-strategist.md` is a Claude Code subagent. In Claude Code, ask for example: *“Use the social-growth-strategist agent to make a channel strategy and OLX/Bazar listings for the bathroom service.”* It researches with sources and writes drafts into `marketing/`; it never posts, signs up or pays.
