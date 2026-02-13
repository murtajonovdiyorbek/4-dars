from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('about/', views.about),
    path('contact/', views.contact),
    path('categories/', views.category),
    path('products/', views.product),
    path('available/', views.available),
]