from django.test import TestCase, Client
from django.core.files.uploadedfile import SimpleUploadedFile
from django.urls import reverse
from PIL import Image
from io import BytesIO
from .models import Visitor, VisitorPhoto
def make_image():
    b=BytesIO(); Image.new("RGB",(20,20),"blue").save(b,format="JPEG")
    return SimpleUploadedFile("test.jpg",b.getvalue(),content_type="image/jpeg")
class VisitorSlideshowTests(TestCase):
    def test_upload_requires_consent(self):
        r=self.client.post(reverse("upload_photos"),{"name":"A","email":"a@example.com","photos":make_image()})
        self.assertEqual(r.status_code,302)
        self.assertEqual(Visitor.objects.count(),0)
    def test_upload_creates_visitor_and_photo(self):
        r=self.client.post(reverse("upload_photos"),{"name":"A","email":"a@example.com","consent":"yes","photos":make_image()})
        self.assertEqual(r.status_code,302)
        self.assertEqual(Visitor.objects.count(),1)
        self.assertEqual(VisitorPhoto.objects.count(),1)
    def test_email_identifies_returning_visitor(self):
        self.client.post(reverse("upload_photos"),{"name":"A","email":"a@example.com","consent":"yes","photos":make_image()})
        self.client.post(reverse("upload_photos"),{"name":"A Updated","email":"a@example.com","consent":"yes","photos":make_image()})
        self.assertEqual(Visitor.objects.count(),1)
        self.assertEqual(VisitorPhoto.objects.count(),2)
    def test_api_lists_photos(self):
        self.client.post(reverse("upload_photos"),{"name":"A","email":"a@example.com","consent":"yes","photos":make_image()})
        self.assertEqual(self.client.get(reverse("slides_api")).json()["slides"].__len__(),1)
