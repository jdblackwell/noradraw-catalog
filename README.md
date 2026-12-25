# NoraDraw Catalog

Curated, kid-friendly coloring templates for [NoraDraw](https://github.com/jdblackwell/noradraw). Every page is original line art released under [CC0-1.0](https://creativecommons.org/publicdomain/zero/1.0/).

- Live catalog: https://noradraw-catalog.pages.dev
- Feed: https://noradraw-catalog.pages.dev/catalog.json

This is a static site. There is no build step. Cloudflare Pages publishes the repository root (`.`).

## Layout

| Path | What it is |
| --- | --- |
| `catalog.json` | Version 1 feed the app reads |
| `pages/<id>.png` | 768×768 black-on-white line art, same size as NoraDraw's built-in `*-line.png` pages |
| `thumbs/<id>.png` | 320×320 previews |
| `index.html` | Browser for the catalog |
| `_headers` | CORS and cache headers |
| `scripts/draw_templates.py` | Draws the starter pack |
| `scripts/validate_catalog.py` | Checks the feed and can rebuild thumbnails |

`catalog.json` lists `themes` and `pages`. Each page has `id`, `title`, `theme`, `level` (0 Quick Color, 1 Explore, 2 Zoom In), `license`, `attribution`, `image`, `thumb`, `width`, and `height`.

## Add a template

1. Add a 768×768 PNG at `pages/<id>.png`. Use pure black outlines on a white background, with closed shapes a child can fill. NoraDraw treats a pixel as ink when its red channel is below 185.
2. Add the page to `catalog.json` and make sure its `theme` is listed in `themes`.
3. Rebuild thumbnails and validate:

```bash
python3 scripts/validate_catalog.py --thumbs
```

To redraw the starter pack from `scripts/draw_templates.py`, install Pillow and cairosvg, then run `python3 scripts/draw_templates.py`.

## Deploy

The Cloudflare Pages project `noradraw-catalog` is connected to this GitHub repo. A push to `main` deploys https://noradraw-catalog.pages.dev automatically.

Manual deploy, if needed:

```bash
npx wrangler pages deploy . --project-name=noradraw-catalog --branch=main
```
