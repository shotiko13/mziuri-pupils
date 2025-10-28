from django.shortcuts import render

from django.http import JsonResponse
from .models import Pupil
# Create your views here.

def index(request):

    pupils = Pupil.objects.all()

    json = [
            {
            "name": p.name,
            "email": p.email,
            "birth date": p.dob,
            "phone number": p.phone_number
        } for p in pupils
    ]

    return JsonResponse(json, safe=False)