from django.urls import path 
from . import views

urlpatterns = [ 
    path('', views.home, name="order-home"),
    path("about/", views.about, name ="order-about"),
    path("contact-us/", views.contact, name ="order-contact-us")
]