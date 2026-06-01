import time  # Helps measure request duration.


class RequestLogMiddleware:
    """Simple middleware to understand request/response flow."""

    def __init__(self, get_response):
        self.get_response = get_response  # Stores next middleware or view.

    def __call__(self, request):
        start_time = time.time()  # Captures request start time.
        response = self.get_response(request)  # Sends request forward and receives response.
        duration = round((time.time() - start_time) * 1000, 2)  # Calculates duration in milliseconds.
        print(f"{request.method} {request.path} completed in {duration} ms")  # Prints basic log.
        return response  # Sends response back to client.

