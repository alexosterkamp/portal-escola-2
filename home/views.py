# /home/views.py
from django.views.generic import TemplateView, View
from django.http import JsonResponse, HttpRequest
from django.utils import timezone
from django.db import models
from .models import CookieConsent
import json

class HomeView(TemplateView):
    template_name = "home/index.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["breadcrumbs"] = [("Home", "")]
        return ctx

class CookieConsentView(View):
    def post(self, request: HttpRequest):
        try:
            data = json.loads(request.body.decode("utf-8"))
            consent = bool(data.get("consent"))
        except Exception:
            consent = False
        CookieConsent.objects.create(
            consent=consent,
            session_key=request.session.session_key or "",
            ip_address=request.META.get("REMOTE_ADDR", ""),
            user_agent=request.META.get("HTTP_USER_AGENT", ""),
            created_at=timezone.now(),
        )
        return JsonResponse({"ok": True})
