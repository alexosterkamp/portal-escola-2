# /home/models.py
from django.db import models

class CookieConsent(models.Model):
    consent = models.BooleanField(default=True)
    session_key = models.CharField(max_length=128, blank=True, default="")
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"Consent({self.consent}) @ {self.created_at:%Y-%m-%d %H:%M}"
