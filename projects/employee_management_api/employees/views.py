from django.core.cache import cache  # Imports cache API.
from rest_framework import status, viewsets  # Imports status codes and ViewSet.
from rest_framework.parsers import FormParser, MultiPartParser  # Parses file upload requests.
from rest_framework.permissions import IsAuthenticated  # Built-in permission class.
from rest_framework.response import Response  # DRF response object.
from rest_framework.views import APIView  # Lower-level class-based API view.

from core.responses import error_response, success_response  # Project custom response helpers.

from .models import Employee, EmployeeDocument  # Imports database models.
from .permissions import IsCreatorOrReadOnly  # Imports custom object permission.
from .serializers import EmployeeDocumentSerializer, EmployeeSerializer  # Imports serializers.


class EmployeeViewSet(viewsets.ModelViewSet):
    """Full CRUD API using ViewSet and Router."""

    queryset = Employee.objects.select_related("created_by").all()  # Base database query.
    serializer_class = EmployeeSerializer  # Serializer used for input and output.
    permission_classes = [IsAuthenticated, IsCreatorOrReadOnly]  # User must login, creator can edit.
    filterset_fields = ["department", "is_active"]  # Supports ?department=engineering.
    search_fields = ["name", "email", "designation"]  # Supports ?search=priya.
    ordering_fields = ["salary", "joining_date", "created_at"]  # Supports ?ordering=-salary.

    def list(self, request, *args, **kwargs):
        cache_key = f"employee_list:{request.get_full_path()}"  # Cache key includes query params.
        cached_response = cache.get(cache_key)  # Tries to read cached list response.

        if cached_response:
            return cached_response  # Returns cached response if available.

        response = super().list(request, *args, **kwargs)  # Uses normal DRF list behavior.
        cache.set(cache_key, response, timeout=60)  # Stores response for 60 seconds.
        return response  # Returns fresh response.

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)  # Saves logged-in user as creator.

    def destroy(self, request, *args, **kwargs):
        employee = self.get_object()  # Gets employee or returns 404.
        employee.delete()  # Deletes employee from database.
        return Response(status=status.HTTP_204_NO_CONTENT)  # 204 response has no body.


class EmployeeDocumentUploadAPIView(APIView):
    """File upload API using APIView."""

    parser_classes = [MultiPartParser, FormParser]  # Allows multipart/form-data uploads.
    permission_classes = [IsAuthenticated]  # Only logged-in users can upload.

    def post(self, request):
        serializer = EmployeeDocumentSerializer(data=request.data)  # Converts request data into serializer.

        if serializer.is_valid():
            document = serializer.save()  # Saves uploaded file and database row.
            data = EmployeeDocumentSerializer(document).data  # Converts saved object to JSON.
            return success_response("File uploaded successfully.", data=data, status_code=status.HTTP_201_CREATED)  # 201 response.

        return error_response("File upload failed.", errors=serializer.errors, status_code=status.HTTP_400_BAD_REQUEST)  # 400 response.


class EmployeeAPIViewExample(APIView):
    """Small APIView example for interview explanation."""

    permission_classes = [IsAuthenticated]  # Login required.

    def get(self, request):
        employees = Employee.objects.all()  # Reads all employee records.
        serializer = EmployeeSerializer(employees, many=True)  # many=True means list of objects.
        return success_response("Employees fetched successfully.", data=serializer.data)  # Returns JSON response.
