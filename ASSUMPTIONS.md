# Assumptions

1. **Identity:** Email address is the returning-visitor identifier. It is normalized to lowercase and unique. It is simple for a demo, not a verified identity; email verification is out of scope.
2. **Name:** Name is collected for display and can be updated on repeat visits.
3. **Consent:** A required checkbox confirms the uploader has permission for every pictured person and accepts public display. No photo appears unless the checkbox is submitted.
4. **Retention:** Previous uploads remain in the rotation until the organizer deletes them through Django admin. A self-service deletion/withdrawal flow is not implemented; privacy page tells visitors how to request removal.
5. **Slideshow:** Every approved image rotates in upload order, with a 10-second default per photo. The display loops indefinitely.
6. **Concurrency:** Uploads are saved to the database/storage; the TV browser polls the API every 5 seconds and refreshes its list when changed. Concurrent submissions are handled as separate database records. There is no priority queue or deduplication.
7. **Validation:** Up to 10 files per request, 8 MB each, JPEG/PNG/WEBP MIME types, and 40-megapixel dimension ceiling. MIME and dimensions are checked server-side; for a production system, re-encode images and inspect file signatures too.
8. **Storage:** Local filesystem media storage is used for simple setup. This is not suitable for multi-server production without shared/object storage.
9. **Display:** A single TV/computer browser runs `/screen/`; no device pairing/authentication is implemented.
10. **Deployment:** No live deployment is supplied. DEBUG is development-only; configure a secret, HTTPS, host allowlist, secure cookies, and production storage before deploying.
11. **Moderation:** Photos are assumed to be acceptable after consent; organizer can disable/remove through admin. No automatic moderation is included.
12. **Time zone:** Asia/Kolkata is selected for the demo.
