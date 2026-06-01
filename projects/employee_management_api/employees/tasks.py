from celery import shared_task  # Decorator used to create Celery tasks.


@shared_task
def send_employee_welcome_email(employee_id):
    """Example background task for Celery learning."""
    print(f"Sending welcome email for employee id {employee_id}")  # Placeholder for real email logic.
    return True  # Celery stores this result if result backend is configured.

