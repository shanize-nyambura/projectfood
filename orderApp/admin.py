from django.contrib import admin

# import the models
from .models import Food

# Register your models here.
admin.site.register(Food)