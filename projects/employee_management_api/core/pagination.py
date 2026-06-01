from rest_framework.pagination import PageNumberPagination  # Page number pagination class.
from rest_framework.response import Response  # DRF response object.


class StandardResultsSetPagination(PageNumberPagination):
    """Pagination format used by list APIs."""

    page_size = 10  # Default items per page.
    page_size_query_param = "page_size"  # Allows ?page_size=20.
    max_page_size = 100  # Prevents very large responses.

    def get_paginated_response(self, data):
        return Response(
            {
                "success": True,  # Shows request was successful.
                "count": self.page.paginator.count,  # Total records.
                "next": self.get_next_link(),  # Next page URL.
                "previous": self.get_previous_link(),  # Previous page URL.
                "results": data,  # Current page data.
            }
        )

