# AI Log

This log is a starter record for the AI-assisted build. Update it with the actual prompts you use, screenshots/notes from your own testing, and the AI tool you used. Do not claim testing that you did not perform.

## Prompts / interactions
1. “Use my reference Django project structure and build a visitor photo slideshow with name, photo upload, and returning visitor support.” Decision: chose Django/SQLite as familiar and locally runnable.
2. “Use email as a visitor key and retain earlier uploads.” Decision: unique normalized email, not name (names can collide).
3. “Add consent before public TV display.” Decision: required checkbox, admin removal, privacy page.
4. “Validate uploads and cap file size.” Decision: 8 MB/file, 10 files, JPEG/PNG/WEBP, 40MP cap.
5. “Make the TV page auto rotate and discover newly uploaded photos.” Decision: browser timer + 5-second API polling.
6. “Create a setup README for Windows.” Decision: PowerShell steps match a typical Windows environment.
7. **AI mistake to watch/fix:** a first implementation could accept uploads without consent. Noticed by reviewing the upload view and added required consent validation + test.
8. **AI mistake to watch/fix:** a first slideshow API could return only newly uploaded files. Requirement includes repeat visitors’ previous photos; corrected API to query all approved photo records.

## Evidence to add after your run
- Record tool/model used, prompt variations, actual errors, screenshots, and fixes you personally made.
- Run `python manage.py test` and record exact result. This document intentionally does not claim test execution in advance.
