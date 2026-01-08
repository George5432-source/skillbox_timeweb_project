from django.db import models
from django.contrib.auth.models import User

# Create your models here.



def profile_images_directory_path(instance: "Profile", filename: str) -> str:
    return f"profile/{instance.profile.pk}/images/{filename}"



class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(max_length=500, blank=True)
    agreement_accepted = models.BooleanField(default=False)
    avatar = models.ImageField(upload_to=profile_images_directory_path, blank=True,
    null=True )





