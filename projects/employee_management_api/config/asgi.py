import os  # Gives access to environment variables.

from django.core.asgi import get_asgi_application  # Creates ASGI app for async servers.

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")  # Loads project settings.

application = get_asgi_application()  # ASGI application object used by deployment servers.

