# The Trvler.co Magazine — Issue 02

Email template for the beehiiv newsletter. Same build as Issue 01
([Email-template](https://github.com/Raja-Sheraz/Email-template)): table layout, inline styles,
headings as images (the 56th Street font does not load in email apps), 700px on desktop and
one column on phones (media query at 719px).

**Preview:** https://raja-sheraz.github.io/magazine-2/

## Files

| File | What it is |
|---|---|
| `index.html` | Browser preview. Images load from `img/`. |
| `beehiiv-snippet.html` | Paste into beehiiv (HTML Snippet block). Images load from `console.trvler.co/email/welcome/r5/`. |
| `make-snippet.py` | Rebuilds `beehiiv-snippet.html` from `index.html` (`python3 make-snippet.py`). |
| `img/` | Artwork. The same files go to the backend folder `public/email/welcome/r5/`. |

## Notes

- Never edit the snippet by hand. Edit `index.html`, then run `make-snippet.py`.
- `r5/` images must be live (backend PR + deploy) before the snippet is pasted in beehiiv.
  Never move or overwrite `r3/` (welcome email) or `r4/` (Issue 01).
- beehiiv post spacing must be Margin 0 / Padding 0, or the email shows narrow on phones.
- Test-send to the TEST segment first: Gmail web, Gmail Android, iPhone Mail.

## Issue 02 build (18 Dec 2026)

- Design: Figma file 9RFX5FjrH7VXADV9Jt3TPH, frame 1903:720, exported at 3x.
- `tools/slice.py` cuts the 3x export into `img/` (run it next to the 3x PNG named `full3x.png`).
- `tools/build.py` writes `index.html` from those slices; then run `make-snippet.py`.
- Cards: photo and text panel are two blocks side by side on desktop (700px) and stack on phones,
  photo first. This works even when the email app drops the `<style>` block.
- Long paragraphs (intro, YouTube card, Never miss, Discover, footer) are live text so they stay
  readable on phones; headings and card panels are images (56th Street font).
- YouTube card links to the channel Videos page, reels link to the Shorts page (confirmed 18 Dec).

## Dark mode (18 Dec 2026)

Gmail apps (Android / iPhone) recolour backgrounds and text in dark mode, but never images.
So in this build every colour lives in an image:
- section backgrounds are tiny colour images (`bg-*.png`, set as `background` + `background-image`),
- box corners and borders are images (`fi-*`, `fn-*`, `fy-*`, `div-v`, `line-*`),
- all text is an image (`x-*.png`, rendered with the real fonts) with the full text in `alt`.
Result: the email looks the same in light and dark mode. beehiiv's own footer is outside this
and follows the reader's theme.
Rebuild: `tools/slice.py` -> `node tools/render.js` (spec from `tools/build3.py ... spec`) -> `tools/build3.py` -> `make-snippet.py`.
