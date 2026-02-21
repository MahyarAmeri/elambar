from django.contrib.auth.models import AbstractUser
from django.db import models
from account_app.models import Ostan

# Create your models here.

class Takhmin(models.Model):
    mabda = models.ForeignKey(Ostan, on_delete=models.CASCADE, related_name='mabda_takhmin')
    maghsad = models.ForeignKey(Ostan, on_delete=models.CASCADE, related_name='maghsad_takhmin')
    hazine = models.BigIntegerField(default=0)

