import os  # Reads values from environment variables.
from pathlib import Path  # Builds file paths safely.


BASE_DIR = Path(__file__).resolve().parent.parent  # Project root folder.
REPO_DIR = BASE_DIR.parent.parent  # Main learning repository folder.

try:
    from dotenv import load_dotenv  # Loads .env files during local development.

    load_dotenv(REPO_DIR / ".env")  # Reads .env from repository root if present.
    load_dotenv(BASE_DIR / ".env")  # Reads .env from project folder if present.
except ImportError:
    pass  # Allows settings to load even before python-dotenv is installed.

SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "change-this-secret-key")  # Use env value in production.

DEBUG = os.environ.get("DJANGO_DEBUG", "1") == "1"  # True in learning, False in production.

ALLOWED_HOSTS = os.environ.get("DJANGO_ALLOWED_HOSTS", "127.0.0.1,localhost").split(",")  # Allowed domains.


INSTALLED_APPS = [
    "django.contrib.admin",  # Django admin panel.
    "django.contrib.auth",  # User, group, and permission system.
    "django.contrib.contenttypes",  # Tracks installed models.
    "django.contrib.sessions",  # Session authentication support.
    "django.contrib.messages",  # Admin messages support.
    "django.contrib.staticfiles",  # Static file handling.
    "rest_framework",  # Django REST Framework.
    "rest_framework.authtoken",  # Token authentication table.
    "django_filters",  # Filtering support for APIs.
    "drf_spectacular",  # Swagger/OpenAPI documentation.
    "employees.apps.EmployeesConfig",  # Employee app created for this project.
]


MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",  # Adds security features.
    "django.contrib.sessions.middleware.SessionMiddleware",  # Enables sessions.
    "django.middleware.common.CommonMiddleware",  # Common request/response helpers.
    "django.middleware.csrf.CsrfViewMiddleware",  # CSRF protection for browser forms.
    "django.contrib.auth.middleware.AuthenticationMiddleware",  # Adds request.user.
    "django.contrib.messages.middleware.MessageMiddleware",  # Adds message framework.
    "django.middleware.clickjacking.XFrameOptionsMiddleware",  # Protects against clickjacking.
    "employees.middleware.RequestLogMiddleware",  # Example custom middleware for learning.
]


ROOT_URLCONF = "config.urls"  # Main URL file.


TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",  # Django template engine.
        "DIRS": [],  # Extra template folders.
        "APP_DIRS": True,  # Looks for templates inside apps.
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",  # Debug info in templates.
                "django.template.context_processors.request",  # Request object in templates.
                "django.contrib.auth.context_processors.auth",  # User object in templates.
                "django.contrib.messages.context_processors.messages",  # Messages in templates.
            ],
        },
    },
]


WSGI_APPLICATION = "config.wsgi.application"  # WSGI app path.


USE_SQLITE = os.environ.get("USE_SQLITE", "1") == "1"  # Keep setup easy for beginner practice.

if USE_SQLITE:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",  # Simple local database for practice.
            "NAME": BASE_DIR / "db.sqlite3",  # SQLite file path.
        }
    }
else:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.postgresql",  # PostgreSQL backend for production-like work.
            "NAME": os.environ.get("POSTGRES_DB", "employee_api_db"),  # Database name.
            "USER": os.environ.get("POSTGRES_USER", "postgres"),  # Database user.
            "PASSWORD": os.environ.get("POSTGRES_PASSWORD", "postgres"),  # Database password.
            "HOST": os.environ.get("POSTGRES_HOST", "localhost"),  # Database host.
            "PORT": os.environ.get("POSTGRES_PORT", "5432"),  # PostgreSQL default port.
        }
    }


AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},  # Blocks weak passwords.
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},  # Requires minimum length.
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},  # Blocks common passwords.
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},  # Blocks only-number passwords.
]


LANGUAGE_CODE = "en-us"  # Default language.
TIME_ZONE = "Asia/Kolkata"  # Indian timezone for logs and date fields.
USE_I18N = True  # Enables internationalization.
USE_TZ = True  # Stores datetimes with timezone support.


STATIC_URL = "static/"  # URL prefix for static files.
STATIC_ROOT = BASE_DIR / "staticfiles"  # Folder used by collectstatic in deployment.
MEDIA_URL = "media/"  # URL prefix for uploaded files.
MEDIA_ROOT = BASE_DIR / "media"  # Folder where uploaded files are stored.


DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"  # Default id field type.


REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework.authentication.SessionAuthentication",  # Useful for browsable API.
        "rest_framework.authentication.TokenAuthentication",  # Simple token auth.
        "rest_framework_simplejwt.authentication.JWTAuthentication",  # JWT auth for modern APIs.
    ],
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.IsAuthenticatedOrReadOnly",  # Anyone can read, login required to write.
    ],
    "DEFAULT_PAGINATION_CLASS": "core.pagination.StandardResultsSetPagination",  # Project pagination class.
    "PAGE_SIZE": 10,  # Default records per page.
    "DEFAULT_FILTER_BACKENDS": [
        "django_filters.rest_framework.DjangoFilterBackend",  # Exact field filtering.
        "rest_framework.filters.SearchFilter",  # Search query support.
        "rest_framework.filters.OrderingFilter",  # Sorting support.
    ],
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",  # Swagger schema generator.
    "EXCEPTION_HANDLER": "core.exceptions.custom_exception_handler",  # Central API error response format.
    "DEFAULT_THROTTLE_CLASSES": [
        "rest_framework.throttling.AnonRateThrottle",  # Limits anonymous users.
        "rest_framework.throttling.UserRateThrottle",  # Limits logged-in users.
    ],
    "DEFAULT_THROTTLE_RATES": {
        "anon": "100/day",  # Anonymous request limit.
        "user": "1000/day",  # Logged-in request limit.
    },
}


SPECTACULAR_SETTINGS = {
    "TITLE": "Employee Management API",  # Swagger title.
    "DESCRIPTION": "Interview-ready Django REST Framework API project.",  # Swagger description.
    "VERSION": "1.0.0",  # API documentation version.
}


CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.locmem.LocMemCache",  # Local memory cache for learning.
        "LOCATION": "employee-api-cache",  # Cache namespace.
    }
}


CELERY_BROKER_URL = os.environ.get("CELERY_BROKER_URL", "redis://localhost:6379/0")  # Redis broker URL.
CELERY_RESULT_BACKEND = os.environ.get("CELERY_RESULT_BACKEND", "redis://localhost:6379/1")  # Redis result URL.
