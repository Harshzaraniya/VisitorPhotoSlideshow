import json
from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import render, redirect
from django.views.decorators.http import require_GET, require_POST
from django.contrib import messages
from django.core.files.images import get_image_dimensions
from django.utils import timezone
from .models import Visitor, VisitorPhoto

ALLOWED_TYPES = {"image/jpeg", "image/png", "image/webp"}
def upload_page(request):
    return render(request, "upload.html", {"max_mb": settings.PHOTO_MAX_MB})
@require_POST
def upload_photos(request):
    name = request.POST.get("name", "").strip()
    email = request.POST.get("email", "").strip().lower()
    consent = request.POST.get("consent")
    photos = request.FILES.getlist("photos")
    if not name or not email:
        messages.error(request, "Please enter your name and email.")
        return redirect("upload")
    if consent != "yes":
        messages.error(request, "Consent is required before photos can be displayed.")
        return redirect("upload")
    if not photos:
        messages.error(request, "Select at least one photo.")
        return redirect("upload")
    max_bytes = settings.PHOTO_MAX_MB * 1024 * 1024
    if len(photos) > 10:
        messages.error(request, "Upload up to 10 photos at a time.")
        return redirect("upload")
    for f in photos:
        if f.size > max_bytes:
            messages.error(request, f"{f.name} exceeds {settings.PHOTO_MAX_MB} MB.")
            return redirect("upload")
        if f.content_type not in ALLOWED_TYPES:
            messages.error(request, f"{f.name}: only JPEG, PNG, or WEBP images are accepted.")
            return redirect("upload")
        try:
            width, height = get_image_dimensions(f)
            if not width or not height or width * height > 40_000_000:
                messages.error(request, f"{f.name} has invalid or overly large image dimensions.")
                return redirect("upload")
        except Exception:
            messages.error(request, f"{f.name} is not a valid image.")
            return redirect("upload")
        f.seek(0)
    visitor, created = Visitor.objects.get_or_create(email=email, defaults={"name": name})
    if not created:
        visitor.name = name
        visitor.last_seen = timezone.now()
        visitor.save()
    for f in photos:
        f.seek(0)
        VisitorPhoto.objects.create(visitor=visitor, image=f, approved_for_display=True)
    messages.success(request, f"Uploaded {len(photos)} photo(s). Your photos are added to the slideshow.")
    return redirect("upload")
def screen(request):
    return render(request, "screen.html", {"slide_seconds": settings.SLIDE_SECONDS})
@require_GET
def slides_api(request):
    qs = VisitorPhoto.objects.filter(approved_for_display=True).select_related("visitor").order_by("uploaded_at")
    return JsonResponse({"slides":[{"id":p.id,"url":p.image.url,"visitor":p.visitor.name,"uploaded":p.uploaded_at.isoformat()} for p in qs],
                        "duration":settings.SLIDE_SECONDS})
@require_POST
def next_slide(request):
    # Display client may report the photo currently shown; this endpoint is a simple heartbeat.
    return JsonResponse({"ok":True,"server_time":timezone.now().isoformat()})
def privacy(request):
    return render(request, "privacy.html")
