import os  # Gives access to environment variables.

from django.core.wsgi import get_wsgi_application  # Creates WSGI app for web servers.

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")  # Loads project settings.

application = get_wsgi_application()  # WSGI application object used by Gunicorn or Apache.

