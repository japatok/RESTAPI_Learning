from django.conf import settings  # Gives access to AUTH_USER_MODEL.
from django.db import models  # Imports Django model fields.


class Employee(models.Model):
    """Employee table used for CRUD API practice."""

    DEPARTMENT_CHOICES = [
        ("engineering", "Engineering"),  # Engineering department.
        ("hr", "HR"),  # Human resources department.
        ("sales", "Sales"),  # Sales department.
        ("finance", "Finance"),  # Finance department.
    ]

    name = models.CharField(max_length=100)  # Employee full name.
    email = models.EmailField(unique=True)  # Unique employee email.
    department = models.CharField(max_length=30, choices=DEPARTMENT_CHOICES)  # Department value.
    designation = models.CharField(max_length=100)  # Job title.
    salary = models.DecimalField(max_digits=10, decimal_places=2)  # Salary with decimals.
    joining_date = models.DateField()  # Employee joining date.
    is_active = models.BooleanField(default=True)  # Soft status flag.
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,  # Links employee to the user who created it.
        on_delete=models.SET_NULL,  # Keeps employee if user is deleted.
        null=True,  # Allows old records without creator.
        blank=True,  # Allows admin forms to save empty creator.
        related_name="created_employees",  # Reverse relation name.
    )
    created_at = models.DateTimeField(auto_now_add=True)  # Set only when created.
    updated_at = models.DateTimeField(auto_now=True)  # Updated every save.

    class Meta:
        ordering = ["-created_at"]  # Newest employees appear first.

    def __str__(self):
        return self.name  # Human-readable name in admin panel.


class EmployeeDocument(models.Model):
    """Uploaded documents connected to an employee."""

    employee = models.ForeignKey(
        Employee,  # Connects document to employee.
        on_delete=models.CASCADE,  # Deletes document row if employee is deleted.
        related_name="documents",  # Allows employee.documents.all().
    )
    file = models.FileField(upload_to="employee_documents/")  # Stores uploaded file path.
    description = models.CharField(max_length=255, blank=True)  # Optional file description.
    uploaded_at = models.DateTimeField(auto_now_add=True)  # Upload timestamp.

    def __str__(self):
        return f"Document for {self.employee.name}"  # Readable admin display.

