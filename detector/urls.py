from django.urls import path
from .views import home, detect_api

urlpatterns = [
    path("", home, name="home"),
    path("api/detect/", detect_api, name="detect_api"),
]
