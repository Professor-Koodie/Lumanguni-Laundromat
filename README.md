# Laundry Service Website (Flask demo)

A responsive, mobile-first 4-page website: Home, About, Request For Quotation and Policy.
Built with Flask, Bootstrap 5 and Bootstrap Icons (both loaded from CDN).

## Project structure

```
app.py                  Flask routes + quote form validation
requirements.txt        Python dependencies
Procfile                Start command for hosts such as Render / Railway / Heroku
templates/
  base.html             Shared layout (top contact bar, navbar, footer)
  index.html            Home
  about.html            About
  quote.html            Request For Quotation
  policy.html           Policy accordion
static/
  css/styles.css        All custom styling
  images/               Put the 4 AI images here (see below)
```

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open http://localhost:5000

## Add the images

Generate the 4 images with the prompts in `static/images/PROMPTS.md` and save them as:

- `static/images/machines.jpg` (16:9)
- `static/images/folded-clothes.jpg` (4:3)
- `static/images/washed-shoes.jpg` (4:3)
- `static/images/hanging-clothes.jpg` (4:3)

Until they exist, a blue placeholder tile is shown, so the layout never breaks.
Tip: export them at about 1600px wide and compress them (e.g. squoosh.app) so pages load fast on mobile data.

## Edit business details

- **Business name**: search for `[Business Name]` in `templates/`. The main edit points are marked with `EDIT BUSINESS NAME` comments in `templates/base.html`.
- **Phone / WhatsApp / Email**: search for `EDIT CONTACT DETAILS`. Each block ends with `END CONTACT DETAILS`. Replace `[Insert Email Address]` (and the `mailto:` link) with the real email.
- The WhatsApp link uses the international format `27847282809` (084 728 2809 with South Africa's +27 code).

## Make it public (works worldwide, on every device)

Push the project to GitHub, then deploy on any Python host. Example with **Render**:

1. New > Web Service > connect your GitHub repo.
2. Build command: `pip install -r requirements.txt`
3. Start command: `gunicorn app:app`
4. Add an environment variable `SECRET_KEY` with a long random value.
5. Deploy. You get an `https://...onrender.com` link to share. Add a custom domain in the host's settings when ready.

Notes:
- The app reads the host-provided `PORT`, binds to `0.0.0.0`, uses gunicorn in production and trusts the host's proxy headers (ProxyFix), so it works behind HTTPS on any host.
- Free tiers often "sleep" when idle, so the first visit can take about 30 seconds. A paid tier or a small always-on VPS avoids this.
- The quote form currently validates and shows a confirmation only. To receive requests, add email sending (e.g. SMTP) or save to a database where `app.py` says `DEMO`.

## Responsiveness

Mobile-first Bootstrap grid, collapsing navbar, fluid type, 44px+ touch targets, lazy-loaded images with fixed aspect ratios (no layout jump), and `viewport-fit=cover` for notched phones. Tested layouts: phones, tablets, laptops and large desktops.
