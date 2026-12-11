"""Адреса приложения about.

Подключаются в core/urls.py внутри i18n_patterns, поэтому на сайте они
выглядят как /ru/about/, /ky/about/, /en/about/ (и то же для галереи).
"""
from django.urls import path

from .views import AboutView, GalleryView

urlpatterns = [
    path("about/", AboutView.as_view(), name="about-url"),
    path("about/gallery/", GalleryView.as_view(), name="gallery-url"),
]
