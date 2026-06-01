from django.apps import AppConfig  # Base class for Django app configuration.


class EmployeesConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"  # Default id field type.
    name = "employees"  # App name used in INSTALLED_APPS.

    def ready(self):
        import employees.signals  # Loads signal handlers when Django starts.

