from django.contrib.auth.models import User  # Imports default Django user.
from rest_framework import status  # Imports HTTP status constants.
from rest_framework.test import APITestCase  # DRF test client base class.

from .models import Employee  # Imports Employee model.


class EmployeeAPITestCase(APITestCase):
    """Basic API tests for interview practice."""

    def setUp(self):
        self.user = User.objects.create_user(username="tester", password="testpass123")  # Creates test user.
        self.client.force_authenticate(user=self.user)  # Logs in test client.

    def test_create_employee(self):
        payload = {
            "name": "Priya Sharma",
            "email": "priya@example.com",
            "department": "engineering",
            "designation": "Backend Developer",
            "salary": "85000.00",
            "joining_date": "2026-06-01",
            "is_active": True,
        }  # JSON body sent to API.

        response = self.client.post("/api/employees/", payload, format="json")  # Sends POST request.

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)  # Checks status code.
        self.assertEqual(Employee.objects.count(), 1)  # Checks database insert happened.

    def test_list_employees(self):
        Employee.objects.create(
            name="Amit Verma",
            email="amit@example.com",
            department="sales",
            designation="Sales Executive",
            salary="50000.00",
            joining_date="2026-06-01",
            created_by=self.user,
        )  # Creates one test employee.

        response = self.client.get("/api/employees/")  # Sends GET request.

        self.assertEqual(response.status_code, status.HTTP_200_OK)  # Checks successful response.

