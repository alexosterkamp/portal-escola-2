# /portal/urls.py
from django.contrib import admin
from django.urls import path, include
from home.views import HomeView, CookieConsentView
from django.views.generic import TemplateView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", HomeView.as_view(), name="home"),
    path("events/", include("events.urls")),
    path("news/", include("news.urls")),
    path("about/", include("about.urls")),
    path("privacy/", TemplateView.as_view(template_name="privacy.html"), name="privacy"),
    path("privacy/consent/", CookieConsentView.as_view(), name="cookie-consent"),
]
