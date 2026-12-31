# MiniKart

A full-stack e-commerce web application built with **Django 6.1** and **PostgreSQL**, featuring an interactive storefront, customer accounts, size-aware cart management, wishlist, order tracking, and dynamic promotional banners.

![Python](https://img.shields.io/badge/Python-3.13.3-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-6.1.2-092E20?logo=django&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-4169E1?logo=postgresql&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)

---

## Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Environment Variables](#environment-variables)
- [Deployment (Render)](#deployment-render)
- [Key Routes](#key-routes)
- [License](#license)
- [Author](#author)

---

## Features

- **Storefront & Dynamic Banners**:
  - Interactive promotional banner carousel managed via Django Admin (`SiteSettings`), with automatic fallback to a default hero section.
  - Featured products (priority-ordered) and latest arrivals on the home page.
  - Paginated product catalog (`/product_list`) and dedicated product detail pages (`/product_des/<pk>`).
- **Size-Aware Cart & Checkout**:
  - Support for sized (`S`, `M`, `L`, `XL`) and size-free products (`has_sizes`).
  - Cart quantity stepper (increment/decrement), item removal, and live order total calculation.
  - Flipkart-style order confirmation modal popup with animated checkmark and quick access to order history.
- **Customer Accounts & Wishlist**:
  - User registration, login, and logout backed by Django authentication and `Customer` profiles.
  - Profile management page to update full name, email, phone number, and shipping address.
  - Persistent wishlist with one-click toggle from product listings and detail pages.
- **Order Management**:
  - Order history view tracking order status (`ORDER_CONFIRMED`, `ORDER_PROCESSED`, `ORDER_DELIVERD`, `ORDER_REJECTED`) and line items.
- **Responsive UI**:
  - Mobile-friendly navigation drawer, dropdown account menu, and responsive product grids.

---

## Tech Stack

- **Backend**: Python 3.13.3, Django 6.1.2
- **Database**: PostgreSQL (`psycopg2-binary`, `dj-database-url`)
- **Frontend**: Django Templates (HTML5), CSS3, Vanilla JavaScript, Google Fonts (`Poppins`), Font Awesome 4
- **Static & Media Handling**: WhiteNoise (`CompressedStaticFilesStorage`), Pillow 13
- **Production Server**: Gunicorn

---

## Project Structure

```text
Minikart/
├── build.sh                     # Render build script (install, collectstatic, migrate)
├── Procfile                     # Gunicorn process definition
├── requirements.txt             # Python dependencies
├── .python-version              # Python 3.13.3
└── minikart/
    ├── manage.py
    ├── minikart/                # Project settings, root URLs, WSGI/ASGI
    ├── customers/               # Customer profiles, auth views, and WishlistItem
    ├── products/                # Product catalog, pagination, and detail views
    ├── orders/                  # Order, OrderedItem, cart, checkout, and order history
    ├── themes/                  # SiteSettings model for promotional banners
    ├── templates/               # HTML templates
    ├── static/                  # Source CSS, JS, and image assets
    └── media/                   # Uploaded product and banner images
```

---

## Getting Started

### Prerequisites

- Python `3.13.3`
- PostgreSQL running locally (or a `DATABASE_URL` connection string)

### Local Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/mohammedashiqued/MiniKart.git
   cd MiniKart
   ```

2. **Create and activate a virtual environment**

   ```bash
   python -m venv .env
   ```

   - **Windows (PowerShell)**:
     ```powershell
     .\.env\Scripts\Activate.ps1
     ```
   - **macOS / Linux**:
     ```bash
     source .env/bin/activate
     ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure the database**

   Create a PostgreSQL database (default name: `minikart_db`) or export `DATABASE_URL` / `DB_*` variables as described in [Environment Variables](#environment-variables).

5. **Run migrations and collect static files**

   ```bash
   python minikart/manage.py migrate
   python minikart/manage.py collectstatic --no-input
   ```

6. **Create an admin superuser** (optional, for adding products and banners)

   ```bash
   python minikart/manage.py createsuperuser
   ```

7. **Start the development server**

   ```bash
   python minikart/manage.py runserver
   ```

   Open `http://127.0.0.1:8000/` in your browser, and `http://127.0.0.1:8000/admin/` to manage products, banners, and orders.

---

## Environment Variables

| Variable | Description | Default |
| --- | --- | --- |
| `SECRET_KEY` | Django cryptographic secret key | Dev fallback key |
| `DEBUG` | Enable debug mode (`True` / `False`) | `True` locally; `False` if `RENDER` is set |
| `ALLOWED_HOSTS` | Comma-separated allowed hostnames | `localhost,127.0.0.1` (when `DEBUG=True`) |
| `CSRF_TRUSTED_ORIGINS` | Comma-separated trusted HTTPS origins | Auto-includes `https://$RENDER_EXTERNAL_HOSTNAME` |
| `DATABASE_URL` | Full PostgreSQL connection URI (SSL required) | — |
| `DB_NAME` | Local PostgreSQL database name | `kart_db` |
| `DB_USER` | Local PostgreSQL username | `postgres` |
| `DB_PASSWORD` | Local PostgreSQL password | `post13` |
| `DB_HOST` | Local PostgreSQL host | `localhost` |
| `DB_PORT` | Local PostgreSQL port | `5432` |
| `DJANGO_SUPERUSER_USERNAME` | Optional auto-created superuser in `build.sh` | — |
| `DJANGO_SUPERUSER_PASSWORD` | Password for auto-created superuser | — |
| `DJANGO_SUPERUSER_EMAIL` | Email for auto-created superuser | — |
| `CLOUDINARY_URL` | Optional Cloudinary URI for persistent media storage | — |
| `CLOUDINARY_CLOUD_NAME` | Cloudinary cloud name (alternative to `CLOUDINARY_URL`) | — |
| `CLOUDINARY_API_KEY` | Cloudinary API key (alternative to `CLOUDINARY_URL`) | — |
| `CLOUDINARY_API_SECRET` | Cloudinary API secret (alternative to `CLOUDINARY_URL`) | — |

---

## Deployment (Render)

This repository includes [build.sh](build.sh) and [Procfile](Procfile) preconfigured for Render:

- **Build Command**: `./build.sh` (installs dependencies, runs `collectstatic`, runs `migrate`, and optionally creates a superuser)
- **Start Command**: `gunicorn --chdir minikart minikart.wsgi:application`

When `DEBUG=False`, [settings.py](minikart/minikart/settings.py) enables HTTPS redirect, HSTS (`31536000` seconds), and secure session/CSRF cookies.

---

## Key Routes

| Path | Description |
| --- | --- |
| `/` and `/home_page` | Storefront home with banner carousel, featured, and latest products |
| `/product_list` | Paginated product catalog |
| `/product_des/<pk>` | Product detail page with size picker, cart, and wishlist actions |
| `/customer/account` | Customer login & registration |
| `/customer/profile` | Customer profile management |
| `/customer/wishlist` | Saved wishlist items |
| `/order/cart` | Shopping cart and checkout confirmation |
| `/order/oders` | Customer order history |
| `/admin/` | Django Admin dashboard |

---

## License

This project is licensed under the **MIT License**.

---

## Author

**Mohammed Ashiqu T** — [GitHub](https://github.com/mohammedashiqued/MiniKart)
