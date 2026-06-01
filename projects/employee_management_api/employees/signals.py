from django.db.models.signals import post_save  # Signal that runs after save.
from django.dispatch import receiver  # Decorator for signal functions.

from .models import Employee  # Imports Employee model.


@receiver(post_save, sender=Employee)
def employee_created_or_updated(sender, instance, created, **kwargs):
    if created:
        print(f"New employee created: {instance.name}")  # Runs after new employee insert.
    else:
        print(f"Employee updated: {instance.name}")  # Runs after existing employee update.

