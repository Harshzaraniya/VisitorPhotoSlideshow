from django.db import migrations, models
import django.db.models.deletion
class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
      migrations.CreateModel(name="Visitor", fields=[("id",models.BigAutoField(primary_key=True,serialize=False)),("name",models.CharField(max_length=100)),("email",models.EmailField(unique=True)),("created_at",models.DateTimeField(auto_now_add=True)),("last_seen",models.DateTimeField(auto_now=True))]),
      migrations.CreateModel(name="VisitorPhoto", fields=[("id",models.BigAutoField(primary_key=True,serialize=False)),("image",models.ImageField(upload_to="visitor_photos/%Y/%m/")),("uploaded_at",models.DateTimeField(auto_now_add=True)),("approved_for_display",models.BooleanField(default=True)),("visitor",models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,related_name="photos",to="visitors.visitor"))]),
    ]
