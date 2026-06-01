from rest_framework.response import Response  # DRF response class.


def success_response(message, data=None, status_code=200):
    """Return one consistent success response format."""
    return Response(
        {
            "success": True,  # Shows request was successful.
            "message": message,  # Human-readable message.
            "data": data,  # Actual API data.
        },
        status=status_code,  # HTTP status code.
    )


def error_response(message, errors=None, status_code=400):
    """Return one consistent error response format."""
    return Response(
        {
            "success": False,  # Shows request failed.
            "message": message,  # Human-readable error message.
            "errors": errors,  # Validation or business error details.
        },
        status=status_code,  # HTTP status code.
    )
