import os  # Gives access to environment variables.

from celery import Celery  # Imports Celery application class.

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")  # Allows Celery to read Django settings.

app = Celery("employee_management_api")  # Creates Celery app for this project.
app.config_from_object("django.conf:settings", namespace="CELERY")  # Reads settings that start with CELERY_.
app.autodiscover_tasks()  # Finds tasks.py files inside installed Django apps.

