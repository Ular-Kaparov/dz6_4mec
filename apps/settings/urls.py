from django.urls import path
from apps.settings import views

urlpatterns = [
    path("", views.site_settings, name="site_settings"),
]
