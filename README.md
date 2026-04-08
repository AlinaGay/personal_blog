# Personal Blog

A simple personal blog built with Python and FastAPI. Server-rendered HTML pages with Jinja2 templates, no JavaScript. Articles are stored as JSON files on the filesystem.

## Features

- **Guest section**: Browse articles on the home page, read individual articles
- **Admin section**: Log in to create, edit, and delete articles via a dashboard
- **Session-based authentication**: Login form with secure cookie, logout support
- **JSON file storage**: Each article is a standalone JSON file — no database needed

## Tech Stack

- Python 3.11+
- FastAPI
- Jinja2 templates
- Uvicorn
- Plain HTML/CSS

## Quick Start

```bash
# Create virtual environment and install dependencies
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Configure admin credentials (optional — defaults to admin/admin)
cp .env.example .env
# Edit .env to set your own ADMIN_USERNAME and ADMIN_PASSWORD

# Start the server
uvicorn src.main:app --reload
```

Open http://localhost:8000 to view the blog.

## Admin Access

1. Go to http://localhost:8000/admin/login
2. Enter your credentials (default: `admin` / `admin`)
3. From the dashboard you can create, edit, and delete articles

## Project Structure

```
src/
├── main.py          # App entry point
├── auth.py          # Session authentication
├── articles.py      # JSON file CRUD
├── utils.py         # Slug generation, helpers
└── routes/
    ├── guest.py     # Public routes (home, article view)
    └── admin.py     # Admin routes (login, dashboard, CRUD)

templates/
├── base.html        # Shared layout
├── guest/           # Public page templates
└── admin/           # Admin page templates

static/style.css     # Styles
data/articles/       # Article JSON files
```
