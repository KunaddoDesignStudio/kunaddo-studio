# Kunaddo Design Studio

Portfolio website for Kunaddo Design Studio (Jeremiah Alagbe, Lagos, Nigeria).

Live: https://kunaddo-studio.pages.dev (Cloudflare Pages project `kunaddo-studio`)

## How it works

A small Python static site generator, no frameworks or dependencies.

- `data.py` holds every project case study, services, FAQ, pricing packages, add-ons and the WhatsApp number.
- `build.py` reads `data.py` and writes the full site to `dist/`: the homepage, one page per project at `work/<slug>/`, about, privacy, 404, sitemap, robots, llms.txt and `_headers`.
- `site/assets/` has the stylesheet, the script, self-hosted fonts (Space Grotesk and Manrope, OFL), the share image and the founder photos.

## Build

```bash
python3 build.py
```

Then zip the contents of `dist/` and upload it to the `kunaddo-studio` Cloudflare Pages project:

```bash
cd dist && zip -r ../kunaddo-design-studio-cloudflare.zip .
```

## Adding case studies

Append a project to `PROJECTS` in `data.py` and rebuild. New projects appear first in the work grid automatically. `UPDATE-PROMPT.md` has the full update workflow.

## Design

Mobile first. Brand colours #4B5320, #FFFFFF, #303821, #E2E8D3, #657037. Fonts Space Grotesk and Manrope. White and green themes, scroll-mask hero, pricing estimator with milestone payments, WhatsApp contact, and motion that respects reduced-motion settings.

All portfolio projects are concepts created for client briefs, not commissioned work.
