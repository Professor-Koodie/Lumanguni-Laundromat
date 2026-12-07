# Lamanguni Laudromat

A responsive static website for the laundromat, built with HTML, CSS and JavaScript. The four pages are at the repository root: `index.html`, `about.html`, `quote.html` and `policy.html`.

## Run locally

From the repository root, run:

```bash
python -m http.server 8000
```

Then open http://localhost:8000.

## GitHub Pages

In the repository settings, open **Pages**, choose **Deploy from a branch**, select `main` and the `/ (root)` folder, then save. The site uses relative links and assets so it also works at the repository's GitHub Pages URL.

## Quote form

The form validates fields in the browser and opens a prefilled email to `mafusenzo7@gmail.com`. Review the draft and press Send in your email app; the static site cannot send email automatically.

## Images

Photos are stored locally under `static/images/` and are free to use under the [Pexels License](https://www.pexels.com/license/). Photographer credits and source links are in `static/images/CREDITS.md`.
