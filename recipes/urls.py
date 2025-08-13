# recipes/urls.py
from django.urls import path
from . import views

app_name = "recipes"

urlpatterns = [
    path("", views.home, name="home"),
    path("api/generate/", views.generate_recipes_api, name="generate_api"),
]
