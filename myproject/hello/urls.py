from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name = "index"),
    path("<str:name>", views.greet, name = "greet"),
    path("abhinash", views.Abhinash, name="abhinash"),
    path("brain", views.brain, name="brain")
]
