"""
WSGI config for sistema_academico project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.2/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

from dotenv import load_dotenv


load_dotenv()
env = os.getenv("DJANGO_ENV")

if env == "prod":
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "sistema_academico.settings.prod")
elif env == "hom":
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "sistema_academico.settings.hom")
else:
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "sistema_academico.settings.dev")

application = get_wsgi_application()
