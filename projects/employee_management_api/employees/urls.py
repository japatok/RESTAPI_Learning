from django.urls import path  # Imports path helper.
from rest_framework.routers import DefaultRouter  # Router creates ViewSet URLs.

from .views import EmployeeAPIViewExample, EmployeeDocumentUploadAPIView, EmployeeViewSet  # Imports API views.


router = DefaultRouter()  # Creates router object.
router.register("employees", EmployeeViewSet, basename="employee")  # Creates CRUD URLs automatically.


urlpatterns = [
    path("employees-api-view/", EmployeeAPIViewExample.as_view(), name="employee-api-view"),  # APIView example URL.
    path("employee-documents/upload/", EmployeeDocumentUploadAPIView.as_view(), name="employee-document-upload"),  # Upload URL.
]

urlpatterns += router.urls  # Adds router-generated URLs.

