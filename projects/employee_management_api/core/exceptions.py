from rest_framework.views import exception_handler  # DRF default exception handler.


def custom_exception_handler(exc, context):
    """Return API errors in one consistent format."""
    response = exception_handler(exc, context)  # Let DRF build the normal error response first.

    if response is not None:
        response.data = {
            "success": False,  # Shows request failed.
            "message": "Request failed",  # Common error message.
            "errors": response.data,  # Original DRF validation or error details.
        }

    return response  # Returns formatted error response.

