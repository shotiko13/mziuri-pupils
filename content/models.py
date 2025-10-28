from django.db import models

# Create your models here.

class Pupil(models.Model):
    name = models.CharField("Name", max_length=50)
    email = models.EmailField("Email", max_length=254)
    phone_number = models.BigIntegerField("Phone Number")
    dob = models.DateField("Date of birth", auto_now=False, auto_now_add=False)

    def __str__(self):
        return self.name
    