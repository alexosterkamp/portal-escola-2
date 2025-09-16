from sistema_academico.settings.base import *

SITE_URL = "https://localhost:3333/"
DEBUG = True
ALLOWED_HOSTS = ['*']

# EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db" / "db.sqlite3",
    }
}

# Arquivos de mídia (uploads)
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "mediafiles"

STATIC_URL = "static/"

# CSRF_TRUSTED_ORIGINS = ["http://localhost", 'https://f823-200-192-66-253.ngrok-free.app']


