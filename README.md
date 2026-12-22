# interior-finishing-works – МЕРА

Website for МЕРА, interior and finishing works (tiles, laminate, bathrooms) with 3D design before the work starts. Jekyll, published with GitHub Pages (Settings → Pages → Deploy from a branch → `main` / root). Bulgarian (default, `/`) and English (`/en/`). Built the same way as `opfondacia.github.io`.

The content and structure proposal (in Bulgarian) is in [SITE-PLAN.md](SITE-PLAN.md).

## Run locally

```bash
bundle install
bundle exec jekyll serve
```

Then open http://localhost:880/interior-finishing-works/ (Bulgarian) or http://localhost:880/interior-finishing-works/en/ (English) – the same path as on GitHub Pages, because of `baseurl`. The port is set in `_config.yml` (`port: 880`): Windows reserves changing blocks of ports above 1024 on this machine.

## Publish on GitHub Pages

The repository is `WhiteLord/interior-finishing-works`, so the site is a *project site*:
**https://whitelord.github.io/interior-finishing-works/**

1. GitHub → the repository → **Settings → Pages** → Source: **Deploy from a branch**, branch `main`, folder `/ (root)` → Save.
2. Every push to `main` rebuilds the site in about a minute (Actions tab shows the "pages build and deployment" run).
3. **Settings → Pages → Enforce HTTPS** stays on.

What the site already does for GitHub Pages:
- Only plugins GitHub Pages allows (`jekyll-sitemap`), and the `github-pages` gem locally, so the local build is the same Jekyll 3.10 as on GitHub.
- Every internal link and image goes through `relative_url`/`absolute_url`, and the lightbox reads `site.baseurl` from `<body data-base>`, so nothing breaks under `/interior-finishing-works/` or on a custom domain.
- GitHub Pages caches files for 10 minutes and you cannot set headers, so `style.css` and `site.js` get `?v=<build time>` – visitors see a new version right after a deploy.
- `404.html` is served by GitHub for any missing page.
- Pretty URLs (`/uslugi/remont-na-bania/`) are folders with `index.html`, which GitHub serves without redirects.
- Social previews are JPEG 1200×630 (`assets/images/social-share.jpg`, `assets/images/og/*.jpg`); WebP is not shown by every messenger.
- Sources that should not be published (`_brand-source/`, `.claude/`, `SITE-PLAN.md`, `marketing/`) are excluded.

### Own domain (later)

1. Buy the domain (e.g. `mera-remont.bg`) and point it at GitHub: an `A` record to `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153` for the bare domain, and a `CNAME` record `www` → `whitelord.github.io`.
2. **Settings → Pages → Custom domain**: enter the domain (this adds a `CNAME` file to the repository), wait for the certificate, tick **Enforce HTTPS**.
3. In `_config.yml`: `url: "https://mera-remont.bg"` and `baseurl: ""`.

### Search engines

- `robots.txt` only counts at the root of a host. On `whitelord.github.io/interior-finishing-works/` it is ignored, so submit the sitemap by hand: Google Search Console → add the URL-prefix property `https://whitelord.github.io/interior-finishing-works/` → Sitemaps → `sitemap.xml`. With an own domain, `robots.txt` works by itself.
- Keep one address per page: GitHub redirects `http://` to `https://` and `/page` to `/page/`, and the canonical links point to the same addresses.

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
python -I _brand-source/build_brand.py                # favicons, social-share.jpg, og/*.jpg (service previews)
```

`build_images.py` lists every image with its source (project folder `D:/Interior`, the PDF and page, or `_brand-source/renders/`). Photos are re-encoded without EXIF, so GPS positions never reach the site.

### New renders from Blender

The renders in `_brand-source/renders/` were made from the saved cameras in `D:/Interior/Blender/Stairs_v02.blend` (EEVEE, 1400×1000), e.g. `CAM_Bath_FromDoor`, `CAM_BathGF_Vanity`, `CAM_Wet_FromDoor`, `CAM_WS_Desks`, `CAM_1F_Office`, `CAM_B2_FromDoor`, `CAM_Tiles_GF`, `CAM_GW_Aerial`, `CAM_TVWall_Oblique`. To add one: render the camera to `_brand-source/renders/<name>.png`, add it to `RENDER_IMAGES` in `build_images.py`, run the script, and add an entry to `_data/gallery.yml`.

### Adding a whole project

`projects:` in `_data/gallery.yml` holds projects shown as their own block on `/obekti/` (title, text, images). The small bathroom was rendered from `D:/Interior/Blender/Banya-panaira.blend` with Cycles (1600×1143, 128 samples, exposure -0.35). To build only some images, name them: `python -I _brand-source/build_images.py D:/Interior small-bath-entry small-bath-top`.

### Adding photos of finished jobs

1. Add the photo to `PHOTOS` in `build_images.py` and run it (this strips EXIF/GPS).
2. Add `- { image: <name>, bg: "…", en: "…" }` under `photos:` in `_data/gallery.yml`. As soon as there is one, `/obekti/` shows these instead of the shell-stage photos.
3. Do not show addresses, faces, number plates or documents; ask the client before publishing their home.

## Adding a service

1. Add an entry to `services` in both i18n files (same `key`; `url` per language).
2. Create `uslugi/<slug>/index.html` and `en/services/<slug>/index.html` with front matter `lang`, `ref: svc-<key>`, `permalink`, `service: <key>` and `{% include pages/service.html %}`.

## SEO checklist after going live

- When there is an own domain: set `url` and `baseurl` in `_config.yml` (see above).
- Google Search Console: add the site, submit `sitemap.xml`.
- Google Business Profile with the same name, phone and city as the site.
- Fill in the TODOs: owner story (`about_page.story`), phone, service area, social links.

## Social growth agent

`.claude/agents/social-growth-strategist.md` is a Claude Code subagent. In Claude Code, ask for example: *“Use the social-growth-strategist agent to make a channel strategy and OLX/Bazar listings for the bathroom service.”* It researches with sources and writes drafts into `marketing/`; it never posts, signs up or pays.
