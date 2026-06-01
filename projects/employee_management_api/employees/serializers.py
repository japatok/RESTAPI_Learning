from rest_framework import serializers  # Imports DRF serializer classes.

from .models import Employee, EmployeeDocument  # Imports models used by serializers.


class EmployeeSerializer(serializers.ModelSerializer):
    """Converts Employee model data to JSON and validates input JSON."""

    created_by_username = serializers.CharField(source="created_by.username", read_only=True)  # Shows creator username.

    class Meta:
        model = Employee  # Serializer is connected to Employee model.
        fields = [
            "id",  # Employee id.
            "name",  # Employee name.
            "email",  # Employee email.
            "department",  # Employee department.
            "designation",  # Employee job title.
            "salary",  # Employee salary.
            "joining_date",  # Employee joining date.
            "is_active",  # Active/inactive status.
            "created_by_username",  # Creator username.
            "created_at",  # Created timestamp.
            "updated_at",  # Updated timestamp.
        ]
        read_only_fields = ["id", "created_by_username", "created_at", "updated_at"]  # Client cannot edit these fields.

    def validate_salary(self, value):
        if value <= 0:
            raise serializers.ValidationError("Salary must be greater than zero.")  # Business validation.
        return value  # Returns valid salary.

    def validate_name(self, value):
        if len(value.strip()) < 2:
            raise serializers.ValidationError("Name must contain at least 2 characters.")  # Name validation.
        return value.strip()  # Removes extra spaces.


class EmployeeDocumentSerializer(serializers.ModelSerializer):
    """Serializer for file upload API."""

    class Meta:
        model = EmployeeDocument  # Serializer is connected to EmployeeDocument.
        fields = ["id", "employee", "file", "description", "uploaded_at"]  # API fields.
        read_only_fields = ["id", "uploaded_at"]  # Auto fields cannot be edited by client.

    def validate_file(self, value):
        max_size = 5 * 1024 * 1024  # 5 MB upload limit.
        if value.size > max_size:
            raise serializers.ValidationError("File size cannot be more than 5 MB.")  # File size validation.
        return value  # Returns valid file.

