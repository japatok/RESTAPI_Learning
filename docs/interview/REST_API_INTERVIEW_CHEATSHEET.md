# REST API Interview Cheat Sheet

Use this file before interviews for fast revision.

## Must-Know Definitions

- **API**: A way for two software systems to communicate.
- **REST API**: An API that uses HTTP methods and resource URLs.
- **Resource**: A real object exposed through API, like employee, product, or order.
- **Endpoint**: A URL where an API can be accessed.
- **JSON**: Common data format used for API request and response.
- **Serializer**: DRF class that converts model objects to JSON and validates input.
- **Authentication**: Confirms who the user is.
- **Authorization**: Confirms what the user is allowed to do.

## HTTP Methods

- **GET**: Read data.
- **POST**: Create data.
- **PUT**: Replace full data.
- **PATCH**: Update partial data.
- **DELETE**: Remove data.

## Status Codes

- **200 OK**: Successful read or update.
- **201 Created**: New object created.
- **204 No Content**: Delete successful.
- **400 Bad Request**: Validation error or invalid input.
- **401 Unauthorized**: Login or token required.
- **403 Forbidden**: User is logged in but not allowed.
- **404 Not Found**: Object or URL does not exist.
- **500 Internal Server Error**: Server-side bug or failure.

## DRF Flow

```text
Client / Postman
    ↓
URL / Router
    ↓
View / ViewSet
    ↓
Serializer
    ↓
Model
    ↓
Database
    ↓
JSON Response
```

## Strong Interview Answer

"In Django REST Framework, the request first reaches the URL or router. The
view handles the business logic. The serializer validates input data and
converts model objects into JSON. The model talks to the database. Finally,
DRF returns a JSON response with a proper HTTP status code."

