# Visitor Photo Slideshow

A Django app inspired by the Django project structure and local SQLite-first setup in the provided BoxPerks reference ZIP. Guests submit their name, email, photos, and explicit public-display consent. The TV display polls for new uploads and rotates approved photos; email identifies returning guests so their older photos remain in the rotation.

## Stack
- Python + Django (server, forms, endpoints, admin)
- SQLite (local persistent data)
- Pillow (image validation)
- HTML/CSS/vanilla JavaScript (upload form and TV display)

## Run on Windows
1. Extract the ZIP and open the project folder in VS Code/Terminal.
2. `py -m venv .venv`
3. `.venv\\Scripts\\Activate.ps1` (PowerShell) or `.venv\\Scripts\\activate` (CMD)
4. `python -m pip install -r requirements.txt`
5. Copy `.env.example` to `.env` (optional for local run; defaults are development only).
6. `python manage.py migrate`
7. `python manage.py runserver`
8. Visitor upload page: http://127.0.0.1:8000/ ; TV slideshow: http://127.0.0.1:8000/screen/ ; admin: http://127.0.0.1:8000/admin/ (create an admin with `python manage.py createsuperuser`).

For the TV/computer, open `/screen/` in a browser and use fullscreen (F11). The display checks for new photos every 5 seconds.

## Behavior
- Returning visitor: normalized email address, unique in database; name may be updated.
- Upload: up to 10 files per submission; JPEG/PNG/WEBP; max 8 MB each by default; dimensions capped at 40 megapixels.
- Display duration: 10 seconds by default (`SLIDE_SECONDS`).
- Old and new photos appear in chronological rotation. Uploads are stored locally under `media/`.
- Consent checkbox is required for public display.

## Commands
`python manage.py test` and `python manage.py check`

No deployment is configured yet; deploy only after production security, storage, and deletion controls are reviewed.
