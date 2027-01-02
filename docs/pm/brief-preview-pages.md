# Brief: Publish `/preview/` HTML pages on GitHub Pages

Date: 2027-01-02 · For: `/orchestrator`

## Goal

Make the redesigned draft example card and the rev. 4 ground rules readable via direct URLs on the existing GitHub Pages site:
- `https://mrstormlars.github.io/ME-Atlas/preview/autoimmunity.html`
- `https://mrstormlars.github.io/ME-Atlas/preview/ground-rules.html`

without changing `cards/`, `drafts/`, the main navigation, or any published page.

## Why

Emailing large standalone HTML attachments is awkward to open on mobile and desktop. Serving the preview files from `/preview/` on the existing Pages domain gives the medical reader clean, direct links while keeping the paused main site and card schema completely untouched until the new rules are locked.

## Done when

1. The site build or Pages workflow (`.github/workflows/pages.yml` or `src/me_atlas/site.py`, whichever is simplest and cleanest) copies:
   - `docs/pm/preview-example-autoimmunity.html` → `build/preview/autoimmunity.html`
   - `docs/pm/preview-ground-rules-rev4.html` (or `preview-ground-rules-rev3.html` if not renamed) → `build/preview/ground-rules.html`
   when those source files exist.
2. Neither preview file is linked from the main navigation, front page, overview page, sitemap, or Zenodo/data export.
3. No file in `cards/`, `drafts/`, `translations/`, or existing rendered pages changes.
4. `uv run pytest` and `uv run ruff check .` pass (including a small test verifying that the preview files are copied when present and skipped cleanly when absent, if done in `site.py`).

## Out of scope

- Replacing `cards/autoimmunity-autoantibodies-b-cells.yaml` or changing the card YAML schema.
- Adding a GoatCounter script or site-wide templates to the preview pages (they remain self-contained standalone HTML files).
- Linking the preview pages from any public page on the site.
