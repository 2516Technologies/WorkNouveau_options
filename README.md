# Work Nouveau: website, palette and logo options

A static presentation site. Angela opens `index.html`, previews three website directions, picks one of six color palettes (it recolors every page live) and one of eight logos, then emails or copies her picks.

## Pages
- `index.html` overview and picker, with live previews of A, B and C
- `site-a.html` Editorial Gold, `site-b.html` Bold Navy, `site-c.html` Playful Collage (full homepages)
- `logos.html` eight logos, the current logo, and the ChatGPT concept sheet

## Launch
- **Bolt.new:** import this folder (or drag all files in) and run it. Bolt will run `npm install` and `npm run dev`.
- **No build tools:** any static host works as is. Locally: `python3 -m http.server` and open http://localhost:8000.
- **Vite:** `npm install`, `npm run dev`, `npm run build`.

## How the palettes work
`assets/styles.css` defines five tokens per palette (`--base --accent --light --support --ink`) under `html[data-palette="..."]`. Every color on the pages uses those tokens, and `assets/presenter.js` sets the attribute and saves the choice in localStorage. To add a palette, add a block in `styles.css` and an entry in `build.py`.

## Rebuild
`python3 build.py` regenerates the pages from `assets/presenter.tpl.js` and the original mockups. Edit the generated HTML directly if you no longer need the generator.

## Notes
- Photos and the current logo load from worknouveau.co, so an internet connection is needed.
- Logos 5 to 8 are vector redraws of the ChatGPT concepts, close but not exact.
- The logo always sits on a fixed navy chip so it never clashes with a palette.
- Picks are returned by `mailto:` to mark@2516technologies.com or copied to the clipboard.
