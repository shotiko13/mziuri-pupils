from django.contrib import admin
from .models import Pupil
# Register your models here.

@admin.register(Pupil)
class PupilAdmin(admin.ModelAdmin):
    pass
