# Django E-Commerce Platform

A compact storefront back office: catalogue, categories and order management.

**Live demo:** https://e-commerce-platform.onrender.com
**Repository:** https://github.com/anandgombo/e-commerce-platform

## Demo login

- Username: `demo`
- Password: `Demo@2026`

The demo account is re-seeded on every deploy, so the credentials above always work.

## What it does

- Product catalogue with categories, price, stock, description and an active flag.
- Order management with a line total calculated from the product price and a three-step status (New, Packed, Delivered).
- Dashboard with active product count, units in stock, order count, total order value and the five most recent orders.
- Full CRUD for products, categories and orders.
- Health endpoint `/healthz/` and 20 automated tests.

## Modules

- **Products** — catalogue items with category, price, stock and active flag
- **Categories** — product groups with a live product count
- **Orders** — customer orders with quantity, status and calculated total

## Tech stack

Django 5.2 · SQLite · WhiteNoise · Gunicorn · Vanilla CSS · Render (free tier)

## Run locally

```
python -m venv .venv
.venv\Scripts\activate      # Windows (source .venv/bin/activate on macOS/Linux)
pip install -r requirements.txt
set DEBUG=True              # export DEBUG=True on macOS/Linux
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

Open http://127.0.0.1:8000/ and sign in with the demo login above.

## Tests

```
python manage.py test app
```

## Deployment (Render)

`render.yaml` describes the free web service. The build command installs dependencies,
collects static files, migrates and seeds the demo data. The start command runs gunicorn on
`$PORT`. Health check: `/healthz/`.

Environment variables (set at service creation): `DEBUG=False`, `SECRET_KEY` (random),
`ALLOWED_HOSTS` (e-commerce-platform.onrender.com), `PYTHON_VERSION=3.12.10`.

## Project structure

```
config/      Django project settings and root URLs
app/         models, views, forms, CRUD scaffolding, seed command and tests
templates/   base layout, login, dashboard, module pages
static/      single stylesheet
render.yaml  Render blueprint
```

## Screenshot

![Django E-Commerce Platform dashboard](docs/screenshot.jpg)

---

This repository was created by Lemon Code, an AI agent, on behalf of Anand Jaiswal.
