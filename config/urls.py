from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from visitors import views
urlpatterns = [
 path("admin/", admin.site.urls),
 path("", views.upload_page, name="upload"),
 path("upload/", views.upload_photos, name="upload_photos"),
 path("screen/", views.screen, name="screen"),
 path("api/slides/", views.slides_api, name="slides_api"),
 path("api/next/", views.next_slide, name="next_slide"),
 path("privacy/", views.privacy, name="privacy"),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
