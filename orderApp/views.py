from django.shortcuts import render
from django.http import HttpResponse
from .models import Food

# Create your views here.

def home(request):
    foods =Food.objects.all()
    context = {"data": foods} # purpose if hold a refe to the data
    return render (request,"orderApp/home.html", context)

def about(request):
    animals =Food.objects.all()
    context = {"data": animals} # purpose if hold a refe to the data
    context={}
    return render(request,"orderApp/about.html", context)

def contact(request):
    context = {} # purpose if hold a refe to the data
    context = {}
    return render(request, "orderApp/contact.html", context)