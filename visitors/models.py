from django.db import models
class Visitor(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    last_seen = models.DateTimeField(auto_now=True)
    def __str__(self):
        return f"{self.name} ({self.email})"
class VisitorPhoto(models.Model):
    visitor = models.ForeignKey(Visitor, on_delete=models.CASCADE, related_name="photos")
    image = models.ImageField(upload_to="visitor_photos/%Y/%m/")
    uploaded_at = models.DateTimeField(auto_now_add=True)
    approved_for_display = models.BooleanField(default=True)
    def __str__(self):
        return f"Photo from {self.visitor.name} at {self.uploaded_at:%Y-%m-%d}"
