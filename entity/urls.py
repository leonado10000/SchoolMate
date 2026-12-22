from django.urls import path
from . import views

def dummy_fnc():
    return

urlpatterns = [
    path("", dummy_fnc, name="")
]
