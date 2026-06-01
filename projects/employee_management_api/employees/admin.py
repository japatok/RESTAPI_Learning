from django.contrib import admin  # Imports Django admin tools.

from .models import Employee, EmployeeDocument  # Imports app models.


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "email", "department", "designation", "is_active")  # Admin table columns.
    list_filter = ("department", "is_active")  # Sidebar filters.
    search_fields = ("name", "email", "designation")  # Admin search fields.


@admin.register(EmployeeDocument)
class EmployeeDocumentAdmin(admin.ModelAdmin):
    list_display = ("id", "employee", "description", "uploaded_at")  # Admin table columns.
    search_fields = ("employee__name", "description")  # Search by employee name or description.

