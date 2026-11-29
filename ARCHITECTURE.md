# Architecture

## Stack choice
The provided reference ZIP is a Django project using SQLite by default, dotenv configuration, separate apps, templates, admin, migrations, and a familiar `manage.py` workflow. This assignment uses Django + SQLite + Pillow and plain browser JavaScript to keep setup straightforward and make the components explainable. No cloud API or paid service is required.

## Data model
- `Visitor`: name, unique email, created timestamp, last-seen timestamp.
- `VisitorPhoto`: visitor foreign key, local image file, upload timestamp, public-display approval flag.

Email matches a returning visitor. A visitor can own multiple photos, across multiple uploads.

## Flow
1. Upload page collects name/email/photos/consent.
2. Server checks consent, count, file size, MIME, and dimensions.
3. Find-or-create visitor by email; save each photo linked to visitor.
4. TV page requests `/api/slides/` and rotates images for 10 seconds.
5. TV refreshes list every 5 seconds, so newly uploaded images join the rotation.

## Diagram
```mermaid
flowchart TD
  A[Visitor Upload Form] --> B[Django Upload View]
  B --> C{Consent + Validation}
  C -->|Pass| D[Visitor record by email]
  D --> E[VisitorPhoto + Media storage]
  E --> F[Slides API]
  G[TV Display Browser] --> F
  F --> G
  G --> H[Rotate photos on timer]
  I[Organizer/Admin] --> J[Review or remove photos]
  J --> E
```

## Limits / next steps
This is a local demo. Production would need verified email, safe image re-encoding, rate limiting, HTTPS, secure hosting/object storage, explicit deletion and consent withdrawal, moderation, and device access controls.
