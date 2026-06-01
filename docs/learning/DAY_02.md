# Day 2 - REST vs SOAP, HTTP Methods, Status Codes, Headers, Parameters

Today your goal is to understand how REST APIs communicate using **HTTP**.

Run:

```powershell
python .\learning\day_02_http_methods.py
python .\learning\day_03_parameters_and_json.py
```

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **REST API Vs SOAP API**

🟩 ANSWER

## **Definition**

**REST** and **SOAP** are two styles for building APIs.

REST is commonly used in modern web and mobile applications.

SOAP is older and more strict, commonly seen in banking or enterprise systems.

## **REST**

- Uses **HTTP methods**
- Usually sends **JSON**
- Lightweight
- Easy to use with frontend and mobile apps

## **SOAP**

- Uses **XML**
- Has strict rules
- Heavier than REST
- Often used in old enterprise systems

## **Interview Answer**

"REST is lightweight, flexible, and commonly uses JSON over HTTP. SOAP is more
strict, XML-based, and heavier. In Django REST Framework, we usually build
REST APIs."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Are HTTP Methods?**

🟩 ANSWER

## **Definition**

HTTP methods tell the server **what action** the client wants to perform.

## **Methods**

- **GET**: Read data
- **POST**: Create data
- **PUT**: Replace full data
- **PATCH**: Update partial data
- **DELETE**: Remove data

## **Employee API Example**

```text
GET     /api/employees/       -> list employees
POST    /api/employees/       -> create employee
GET     /api/employees/1/     -> get one employee
PUT     /api/employees/1/     -> replace full employee
PATCH   /api/employees/1/     -> update salary only
DELETE  /api/employees/1/     -> delete employee
```

## **Common Mistake**

Do not use **GET** for creating or deleting data.

GET should be safe and should only read data.

## **Interview Answer**

"HTTP methods define the action. GET reads, POST creates, PUT replaces, PATCH
partially updates, and DELETE removes a resource."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Are HTTP Status Codes?**

🟩 ANSWER

## **Definition**

HTTP status codes tell the client **what happened** to the request.

## **Important Codes**

- **200 OK**: Request successful
- **201 Created**: New object created
- **204 No Content**: Deleted successfully
- **400 Bad Request**: Invalid input
- **401 Unauthorized**: Login/token missing
- **403 Forbidden**: Logged in but not allowed
- **404 Not Found**: Data or URL not found
- **500 Internal Server Error**: Server bug

## **Real Project Usage**

```python
from rest_framework import status  # Imports readable status code names

return Response(data, status=status.HTTP_201_CREATED)  # Sends 201 after create
```

## **Interview Answer**

"Status codes describe the result of an API request. For example, 200 means
success, 201 means created, 400 means bad input, 401 means authentication is
required, 403 means permission denied, 404 means not found, and 500 means
server error."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Are Headers?**

🟩 ANSWER

## **Definition**

Headers are extra information sent with request or response.

## **Common Headers**

- **Content-Type**: Format of request body
- **Accept**: Format client wants in response
- **Authorization**: Token or JWT for login

## **Example**

```http
POST /api/employees/ HTTP/1.1
Content-Type: application/json
Authorization: Bearer access_token_here
```

## **Interview Answer**

"Headers carry metadata about the request or response. In REST APIs, headers
are used for content type, authentication token, caching, and security."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **Path Parameters Vs Query Parameters**

🟩 ANSWER

## **Path Parameter**

Used to identify a specific resource.

```text
/api/employees/10/
```

Here **10** is a path parameter.

## **Query Parameter**

Used for filtering, searching, pagination, and ordering.

```text
/api/employees/?department=engineering&page=2
```

Here **department** and **page** are query parameters.

## **Interview Answer**

"Path parameters identify a resource, like employee id in `/api/employees/10/`.
Query parameters modify a list request, like filtering or pagination in
`?department=engineering&page=2`."

## **Done Checklist**

- [ ] I can explain all 5 HTTP methods
- [ ] I can explain 200, 201, 400, 401, 403, 404, 500
- [ ] I know why Authorization header is used
- [ ] I know path vs query parameters

