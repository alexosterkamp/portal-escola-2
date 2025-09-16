#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys

<<<<<<< HEAD

def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portal.settings')
    try:
        from django.core.management import execute_from_command_line
=======
from dotenv import load_dotenv


def main():
    """Run administrative tasks."""

    load_dotenv()
    env = os.getenv("DJANGO_ENV")

    if env == "prod":
        os.environ.setdefault("DJANGO_SETTINGS_MODULE", "sistema_academico.settings.prod")
    elif env == "hom":
        os.environ.setdefault("DJANGO_SETTINGS_MODULE", "sistema_academico.settings.hom")
    else:
        os.environ.setdefault("DJANGO_SETTINGS_MODULE", "sistema_academico.settings.dev")

    try:
        from django.core.management import execute_from_command_line
        from django.core.management.commands.runserver import Command as runserver

        port = os.getenv("DJANGO_PORT")

        runserver.default_port = port
>>>>>>> 28da568 (versão 2)
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
<<<<<<< HEAD
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
=======
    
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
>>>>>>> 28da568 (versão 2)
    main()
