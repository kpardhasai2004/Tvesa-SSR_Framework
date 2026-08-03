from django.urls import path
from .views import about, dashboard, home

urlpatterns = [
    path("", home, name="home"),
    path("dashboard", dashboard, name="dashboard"),
    path("about", about, name="about"),
]
