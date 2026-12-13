# Profile artwork

`profile-hero.png` is the README banner, rendered at 2× for readable GitHub scaling.
`profile-hero.svg` is the self-contained editable composition; the original
vector workspace, Forest Terminal raster, unchanged duck sprite and licensed Manrope font live in
`source/`. See `../design/profile-refresh.md` for provenance and content sources.

Rebuild the SVG with Python 3:

```sh
python scripts/build-banner.py
```

Render its PNG with a Playwright-equipped Node environment:

```sh
node scripts/render-banner.cjs
```

Set `PROFILE_PLAYWRIGHT` to an existing Playwright module path if it is installed
outside this repository. `PROFILE_BROWSER_CHANNEL=chrome` can use an existing
Chrome installation instead of a separately installed Playwright Chromium.
The public profile itself needs no Node/Python runtime,
JavaScript, external image service or scheduled workflow.

The hand-authored illustrations in assets/profile-work accompany the current
publication and project links. They are editorial illustrations, with no
measured results shown. The SVG files are the editable source.

The document keys in assets/profile-links use the same paper and navy palettes
as the site. The SVGs adapt to the browser theme. Their linked alt text supplies
the action names for readers who browse without images.

The SmokeNet cover uses a stylised line on a CRT grid. It does not plot measured
values. The duck-break illustration reuses the original profile sprite and
animates once when opened. Build it with python3 scripts/build-duck-break.py.
The animated asset shows a still pose when reduced motion is enabled.
