# Day 1 - API, REST API, Request, Response, JSON

Today your goal is to understand **what APIs are** and how frontend, backend,
and database communicate.

Run the practice file:

```powershell
python .\learning\day_01_api_basics.py
```

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Is An API?**

🟩 ANSWER

## **Definition**

An **API** means **Application Programming Interface**.

In simple English:

- It is a way for **two software systems to talk**
- One system sends a **request**
- Another system sends a **response**

## **Real-World Scenario**

In an employee app:

- Frontend asks: **Show all employees**
- Backend receives the request
- Backend gets data from database
- Backend sends employee data as JSON

## **Workflow**

```text
React / Mobile App / Postman
        ↓ Request
Django REST API
        ↓ Query
PostgreSQL Database
        ↓ Data
JSON Response
```

## **Interview Answer**

"An API is a communication bridge between two software systems. In backend
development, APIs allow frontend apps, mobile apps, or third-party systems to
send requests and receive responses from the server."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Is A REST API?**

🟩 ANSWER

## **Definition**

A **REST API** is an API that follows REST principles and uses **HTTP**.

REST means **Representational State Transfer**.

## **Key Points**

- REST works with **resources**
- Resources are represented by **URLs**
- Actions are represented by **HTTP methods**
- Data is usually exchanged as **JSON**

## **Example**

```text
GET    /api/employees/     -> Get employees
POST   /api/employees/     -> Create employee
GET    /api/employees/1/   -> Get employee 1
PATCH  /api/employees/1/   -> Update employee 1
DELETE /api/employees/1/   -> Delete employee 1
```

## **Interview Answer**

"A REST API is a web API that uses HTTP methods like GET, POST, PUT, PATCH,
and DELETE to perform operations on resources. Resources are exposed through
URLs and data is commonly exchanged using JSON."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Are Request And Response?**

🟩 ANSWER

## **Definition**

A **request** is what the client sends to the server.

A **response** is what the server sends back to the client.

## **Request Contains**

- **URL**
- **HTTP method**
- **Headers**
- **Body**
- **Query parameters**

## **Response Contains**

- **Status code**
- **Headers**
- **JSON data**
- **Error message if something failed**

## **Example Request**

```http
GET /api/employees/1/ HTTP/1.1
Accept: application/json
Authorization: Bearer access_token_here
```

## **Example Response**

```json
{
  "id": 1,
  "name": "Priya Sharma",
  "department": "Engineering"
}
```

## **Interview Answer**

"A request is sent by the client to the backend API. A response is sent back by
the server. The response usually contains a status code and JSON data."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Is JSON?**

🟩 ANSWER

## **Definition**

**JSON** means **JavaScript Object Notation**.

It is a lightweight format for sending data between client and server.

## **Example**

```json
{
  "id": 1,
  "name": "Amit Verma",
  "email": "amit@example.com",
  "is_active": true
}
```

## **Why APIs Use JSON**

- Easy to read
- Easy for frontend to parse
- Easy for backend to create
- Supported by almost every language

## **Python Example**

```python
import json  # Imports Python JSON library

employee = {  # Creates Python dictionary
    "id": 1,  # Stores employee id
    "name": "Priya",  # Stores employee name
    "department": "Engineering"  # Stores employee department
}

json_data = json.dumps(employee)  # Converts Python dictionary to JSON string
print(json_data)  # Prints JSON text
```

## **Interview Answer**

"JSON is a lightweight data format used for API request and response. In REST
APIs, JSON is commonly used because it is readable and easy for frontend and
backend systems to understand."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **Day 1 Interview Practice**

🟩 ANSWER

## **Questions**

- What is an API?
- What is REST API?
- What is request and response?
- Why do APIs use JSON?
- What is an endpoint?

## **Strong Short Answer**

"An API allows systems to communicate. A REST API uses HTTP methods and URLs to
work with resources. The client sends a request, the server processes it, and
the server returns a JSON response with a status code."

## **Done Checklist**

- [ ] I ran `learning/day_01_api_basics.py`
- [ ] I can explain API in simple English
- [ ] I can explain request and response
- [ ] I can recognize JSON data

