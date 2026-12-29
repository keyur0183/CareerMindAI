# CareerMind AI

Django-based career guidance application for student and early-career profiles. It includes Django authentication, editable career data, resume text extraction, explainable career matching, skill-gap suggestions, saved assessments, a learning roadmap, and a rule-based career assistant.

## Run locally

Use Python 3.10 or later. From this folder, run:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/`. Create an account and complete an assessment. Career data is loaded automatically by migrations.

## Django administration

Create a staff account and open `http://127.0.0.1:8000/admin/`:

```powershell
python manage.py createsuperuser
```

Use Django's built-in admin to manage careers, user profiles, and saved assessments. There is no separate administration panel. Career records control the roles shown to users, including skill lists, domains, roadmaps, learning resources, and whether a role is active.

## Features

- Django-managed sign-up, sign-in by username or email, sign-out, and profile updates.
- Private career assessment history and ownership-checked assessment detail pages.
- Optional PDF, DOCX, and TXT resume upload (up to 5 MB) with local text extraction and skill keyword detection.
- Explainable career catalog matching using skill coverage, interest keywords, education relevance, and experience.
- Per-role matched skills, skill gaps, readiness indicator, and editable learning-roadmap steps.
- Session-based career assistant for resume, interview, learning, and career-planning prompts.
- Staff tools exposed only through Django admin.

The matching and readiness calculations are deterministic, catalog-based heuristics. They are not a trained or validated machine-learning model, an employment prediction, or salary guarantees. The assistant uses local response rules; it does not call an external LLM service. Resume files are kept in the configured Django media storage and should be handled as personal data.

## Configuration and deployment notes

- Set `DJANGO_SECRET_KEY` to a private random value outside local development.
- Set `DJANGO_ALLOWED_HOSTS` to a comma-separated list of deployed hostnames.
- Set `DJANGO_DEBUG=false` in production and configure HTTPS, secure cookies, a production database, static/media storage, backups, and logging.
- The default development database is SQLite. The models can also use a supported Django database configured via `DATABASES`.
- Django's development server is not intended for production.

## Validation

```powershell
python manage.py check
python manage.py test career
```
