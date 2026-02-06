# DRF Portfolio Project Template (Cinema-style)

This repository is a **ready-to-run starter template** for your 2nd portfolio project.
It mirrors the typical requirements from the Cinema Shop task set:

- Django REST Framework API
- JWT authentication (SimpleJWT)
- Swagger / OpenAPI docs (drf-spectacular)
- Throttling: **10 req/min** (anon), **30 req/min** (auth)
- Filtering + search + ordering
- Tests (pytest) for a ViewSet
- Optional Docker setup
- `.env.sample` for configuration
- Place for DB diagram (`docs/db_diagram.png`)

## ✅ What to change for your chosen Theory-project
1. Replace the example domain **CatalogItem / Category** with your project models.
2. Adjust endpoints, serializers, filters, permissions.
3. Update DB diagram in `docs/` (create in draw.io and export PNG).
4. Add screenshots of Browsable API into your PR description.

---

## Features (example)
- Auth via JWT (`/api/auth/token/`, `/api/auth/token/refresh/`)
- Categories CRUD
- Catalog items CRUD
- Filter items by `title`, `category`, `status`
- Search items by title/description
- Ordering by `created_at`, `title`
- Custom action: publish/unpublish item

---

## Tech Stack
- Python 3.10+
- Django 4.2
- Django REST Framework
- drf-spectacular (Swagger/OpenAPI)
- SimpleJWT
- django-filter
- pytest + pytest-django

---

## Run locally (no Docker)

### 1) Create venv & install deps
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2) Environment variables
Copy:
```bash
cp .env.sample .env
```

### 3) Migrate & create superuser
```bash
python manage.py migrate
python manage.py createsuperuser
```

### 4) Run server
```bash
python manage.py runserver
```

Open:
- Browsable API: `http://127.0.0.1:8000/api/`
- Swagger UI: `http://127.0.0.1:8000/api/schema/swagger-ui/`

---

## Run tests
```bash
pytest
```

---

## Docker (optional)
```bash
docker compose up --build
```

Then in another terminal:
```bash
docker compose exec web python manage.py migrate
docker compose exec web python manage.py createsuperuser
```

---

## DB diagram
Put exported image here:
- `docs/db_diagram.png`

---

## Screenshots for PR
In your PR description, attach screenshots of:
- `/api/`
- `/api/items/` list + detail
- `/api/schema/swagger-ui/`
- Filter example (`?status=draft` etc.)
