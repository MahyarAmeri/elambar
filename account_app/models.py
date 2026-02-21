from django.db import models
from django.contrib.auth.models import User




class Ostan(models.Model):
    name = models.CharField(max_length=80)
    code = models.SmallIntegerField(unique=True, primary_key=True)
    def __str__(self):
        return self.name

class Shahr(models.Model):
    name = models.CharField(max_length=80)
    code = models.SmallIntegerField(unique=True, primary_key=True)
    def __str__(self):
        return self.name

class Mashine(models.Model):
    name = models.CharField(max_length=80)
    def __str__(self):
        return self.name

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    ostan = models.ForeignKey(Ostan, null=True, blank=True, on_delete=models.CASCADE)
    ranande = models.BooleanField(default=False)
    motesadi = models.BooleanField(default=False)
    modir = models.BooleanField(default=False)
    phone = models.CharField(max_length=11)
    meli_code = models.CharField(max_length=10)
    mashine = models.ForeignKey(Mashine, blank=True, null=True, on_delete=models.CASCADE)
    active = models.BooleanField(default=True)
    count_report = models.IntegerField(default=0)
    count_massage = models.IntegerField(default=0)
    def __str__(self):
        return self.user.username


class Jens(models.Model):
    name = models.CharField(max_length=80)
    def __str__(self):
        return self.name


class Bar(models.Model):
    motesadi = models.ForeignKey(Profile, on_delete=models.CASCADE)
    Mashine = models.ManyToManyField(Mashine)
    mabda = models.ForeignKey(Ostan, on_delete=models.CASCADE, related_name='mabda_bar_set')
    maghsad = models.ForeignKey(Ostan, on_delete=models.CASCADE, related_name='maghsad_bar_set')
    vazn = models.FloatField(default=0.0)
    jens = models.ForeignKey(Jens, on_delete=models.CASCADE)
    hazine = models.IntegerField(default=0)
    text = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.motesadi.user.username


class Report(models.Model):
    reporter = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='reporter')
    reported = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='reported')
    description = models.TextField()
    chek = models.BooleanField(default=False)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.reported.user.username