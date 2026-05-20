# E-commerce (FastAPI)

A small demo storefront: product listings for men and women, browser-based cart (localStorage), sign-up / login (local demo), checkout and OTP flow, and toast notifications. Built with **FastAPI**, **Jinja2**, and **Uvicorn**.

## Requirements

- Python **3.10+**
- pip

## Quick start

From the project root (`E-commerce`):

```bash
# Create a virtual environment (recommended)
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate

# Install the app in editable mode
pip install -e .

# Run the server
python -m uvicorn ecommerce.main:app --reload --host 127.0.0.1 --port 8000
```

Open **http://127.0.0.1:8000/** for the home page.

- Interactive API docs: **http://127.0.0.1:8000/docs**
- Health check: **http://127.0.0.1:8000/health**

## Project layout

| Path | Purpose |
|------|--------|
| `src/ecommerce/` | Application package (`main.py`, API routes, services, schemas) |
| `src/ecommerce/data/` | Product catalogs (`mens_catalog.json`, `womens_catalog.json`) |
| `templates/` | Jinja2 HTML pages |
| `static/` | CSS, JavaScript, images (`css/`, `js/`, `img/`) |
| `pyproject.toml` | Package metadata and dependencies |
| `requirements.txt` | Pip-compatible dependency list |

## Configuration

**Store name and footer line** live in `src/ecommerce/core/config.py` (`SITE = SiteBranding(...)`). Adjust `line1`, `line2`, and `footer_tagline` to match your branding.

## Features (demo)

- **Home**, **Men**, **Women** with sort (price / name) and brand filter (data-driven).
- **Cart** with promo code `subodh30` (30% off) and duplicate-item check on “Add to cart”.
- **Sign up / Login** using `localStorage` (no server-side user database).
- **Checkout / OTP** mock flow; see hints on those pages for test values.
- **Toasts** instead of browser `alert()` for most messages.

## REST API (v1)

Base URL: `/api/v1`

- `GET /products/men` — optional query: `sort_price` (`lth` \| `htl`), `sort_name` (`asc` \| `desc` \| `dec`), `brand`
- `GET /products/women` — same query parameters
- `GET /products/brands/men` / `GET /products/brands/women` — JSON list of brands

## Development notes

- Catalog JSON is read from disk on each listing request (no in-memory cache), so edits to `data/*.json` show up after refresh.
- Reinstall after dependency changes: `pip install -e .`
- Generated folders such as `*.egg-info` and `__pycache__` can be deleted; they are recreated when you install or run Python.

## License

Use and modify for your own learning or projects; add a license file if you distribute the code.
