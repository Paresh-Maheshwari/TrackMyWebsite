from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class ShortLink(models.Model):
    short_link = models.CharField(max_length=64, unique=True)
    original_link = models.URLField()
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    unique_id = models.CharField(max_length=16, unique=True)

