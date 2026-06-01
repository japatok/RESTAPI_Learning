from django.conf import settings  # Reads DEBUG and media settings.
from django.conf.urls.static import static  # Serves media files in development.
from django.contrib import admin  # Django admin site.
from django.urls import include, path  # URL helper functions.
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView  # Swagger views.
from rest_framework.authtoken.views import obtain_auth_token  # Token auth endpoint.
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView  # JWT endpoints.


urlpatterns = [
    path("admin/", admin.site.urls),  # Admin panel URL.
    path("api/", include("employees.urls")),  # Employee app API URLs.
    path("api/auth/token/", obtain_auth_token),  # Simple token authentication endpoint.
    path("api/auth/jwt/create/", TokenObtainPairView.as_view(), name="jwt-create"),  # Creates access and refresh token.
    path("api/auth/jwt/refresh/", TokenRefreshView.as_view(), name="jwt-refresh"),  # Creates new access token.
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),  # OpenAPI JSON schema.
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),  # Swagger UI.
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)  # Serves uploads locally.

