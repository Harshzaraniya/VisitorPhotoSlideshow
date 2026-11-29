from django.contrib import admin
from .models import Visitor, VisitorPhoto
class PhotoInline(admin.TabularInline):
    model = VisitorPhoto
    extra = 0
@admin.register(Visitor)
class VisitorAdmin(admin.ModelAdmin):
    list_display = ("name","email","created_at","last_seen")
    search_fields = ("name","email")
    inlines = [PhotoInline]
@admin.register(VisitorPhoto)
class VisitorPhotoAdmin(admin.ModelAdmin):
    list_display = ("visitor","uploaded_at","approved_for_display")
    list_filter = ("approved_for_display","uploaded_at")
