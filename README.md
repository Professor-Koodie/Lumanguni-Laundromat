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

The form validates fields in the browser and shows a confirmation. It does not send or store submissions; receiving requests requires a form service or backend.

## Images

Photos are stored locally under `static/images/` and are free to use under the [Pexels License](https://www.pexels.com/license/). Photographer credits and source links are in `static/images/CREDITS.md`.
