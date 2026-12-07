"""
Flask backend for the laundry service website demo.

Handles page routes and the Request For Quotation form (POST /quote).
All custom styling lives in static/css/styles.css and all markup in templates/.
"""
import os
import re
from datetime import datetime, time

from flask import Flask, render_template, request
from werkzeug.middleware.proxy_fix import ProxyFix

app = Flask(__name__)

# --- Hosting-safe configuration ---------------------------------------------
# Hosting platforms (Render, Railway, Heroku, PythonAnywhere, etc.) put a proxy
# in front of the app. ProxyFix makes Flask honour the real host/scheme so links
# and redirects work correctly on the public URL, from any country or device.
app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1, x_prefix=1)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "change-me-in-production")
app.config["MAX_CONTENT_LENGTH"] = 64 * 1024  # reject oversized form posts

# --- Business rules (edit here if hours change) ------------------------------
OPEN_TIME = time(8, 30)
CLOSE_TIME = time(18, 0)

SERVICES = [
    "Clothing Wash, Dry, Fold & Staysoft - R26/kg",
    "Sleeping Blankets",
    "Living Room Carpets",
    "Washed Shoes",
    "Hanging Clothes Deodorizing",
]

PHONE_RE = re.compile(r"^\+?[0-9 ()-]{9,18}$")
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


@app.after_request
def add_headers(response):
    """Basic security headers and sensible caching for static files."""
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "SAMEORIGIN"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    if request.path.startswith("/static/"):
        response.headers["Cache-Control"] = "public, max-age=86400"
    return response


@app.route("/")
def index():
    return render_template("index.html", active="home")


@app.route("/about")
def about():
    return render_template("about.html", active="about")


@app.route("/policy")
def policy():
    return render_template("policy.html", active="policy")


def validate_quote(form):
    """Return (cleaned_data, errors) for the quotation form."""
    errors = {}
    data = {
        "name": form.get("name", "").strip(),
        "phone": form.get("phone", "").strip(),
        "email": form.get("email", "").strip(),
        "services": [s for s in form.getlist("services") if s in SERVICES],
        "quantity": form.get("quantity", "").strip(),
        "pickup_time": form.get("pickup_time", "").strip(),
        "notes": form.get("notes", "").strip(),
    }

    if len(data["name"]) < 2 or len(data["name"]) > 80:
        errors["name"] = "Please enter your full name."

    if not PHONE_RE.match(data["phone"]):
        errors["phone"] = "Please enter a valid phone or WhatsApp number."

    if not EMAIL_RE.match(data["email"]) or len(data["email"]) > 120:
        errors["email"] = "Please enter a valid email address."

    if not data["services"]:
        errors["services"] = "Please select at least one service."

    if not data["quantity"] or len(data["quantity"]) > 60:
        errors["quantity"] = "Please enter an estimated weight (kg) or item quantity."

    try:
        picked = datetime.strptime(data["pickup_time"], "%H:%M").time()
        if not (OPEN_TIME <= picked <= CLOSE_TIME):
            errors["pickup_time"] = "Please choose a time between 08:30 AM and 18:00 PM."
    except ValueError:
        errors["pickup_time"] = "Please choose a drop-off/pickup time."

    if len(data["notes"]) > 800:
        errors["notes"] = "Notes must be under 800 characters."

    return data, errors


@app.route("/quote", methods=["GET", "POST"])
def quote():
    if request.method == "POST":
        data, errors = validate_quote(request.form)
        if errors:
            return render_template(
                "quote.html", active="quote", services=SERVICES,
                data=data, errors=errors, submitted=False,
            ), 400
        # DEMO: here you would email the request or save it to a database.
        return render_template(
            "quote.html", active="quote", services=SERVICES,
            data=data, errors={}, submitted=True,
        )
    return render_template(
        "quote.html", active="quote", services=SERVICES,
        data={"services": []}, errors={}, submitted=False,
    )


@app.errorhandler(404)
def not_found(_e):
    return render_template("index.html", active="home"), 404


if __name__ == "__main__":
    # 0.0.0.0 makes the app reachable from other devices on the network and on
    # hosting platforms. PORT is supplied by the host; debug is off by default.
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=os.environ.get("FLASK_DEBUG") == "1")
