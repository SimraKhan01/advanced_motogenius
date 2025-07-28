from django.db import models
from django.contrib.auth.models import User
from django.contrib.postgres.fields import ArrayField

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    vehicles = ArrayField(models.CharField(max_length=100), default=list, blank=True)  # Array for vehicles
    about = models.TextField(blank=True, null=True)  # Editable about section

    def __str__(self):
        return self.name