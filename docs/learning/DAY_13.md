# Day 13 - Exception Handling, Custom Response, API Testing, Postman

Today your goal is to make APIs predictable and testable.

Open:

```text
projects/employee_management_api/core/exceptions.py
projects/employee_management_api/core/responses.py
projects/employee_management_api/employees/tests.py
postman/Employee_Management_API.postman_collection.json
```

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Is Exception Handling In APIs?**

🟩 ANSWER

## **Definition**

Exception handling means returning clean error responses when something goes
wrong.

## **Examples**

- Validation failed
- Object not found
- Permission denied
- Token invalid
- Server error

## **Bad Error Response**

```text
Traceback shown to user
```

## **Good Error Response**

```json
{
  "success": false,
  "message": "Request failed",
  "errors": {
    "email": [
      "This field must be unique."
    ]
  }
}
```

## **Interview Answer**

"Exception handling ensures API errors are returned in a consistent JSON
format instead of exposing raw server errors."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Is Custom Response Format?**

🟩 ANSWER

## **Definition**

A custom response format means all success responses follow the same structure.

## **Code**

```python
def success_response(message, data=None, status_code=200):  # Helper function
    return Response(  # Creates DRF response
        {
            "success": True,  # Common success flag
            "message": message,  # Response message
            "data": data,  # Actual response data
        },
        status=status_code,  # HTTP status code
    )
```

## **Why This Code Is Written**

- Frontend gets predictable response
- API becomes easier to debug
- Team follows one response style

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **How Do You Test APIs In DRF?**

🟩 ANSWER

## **Code**

```python
class EmployeeAPITestCase(APITestCase):  # DRF test case class
    def setUp(self):  # Runs before each test
        self.user = User.objects.create_user(username="tester", password="testpass123")  # Creates user
        self.client.force_authenticate(user=self.user)  # Logs in test client

    def test_create_employee(self):  # Test function
        response = self.client.post("/api/employees/", payload, format="json")  # Sends POST request
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)  # Checks response code
```

## **Why Testing Is Important**

- Catches bugs early
- Confirms status codes
- Confirms database changes
- Builds confidence before deployment

## **Run Tests**

```powershell
python manage.py test
```

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **How Is Postman Used?**

🟩 ANSWER

## **Postman Helps You**

- Send GET, POST, PATCH, DELETE requests
- Add headers
- Add JSON body
- Add JWT token
- Test status codes
- Save API collections

## **JWT Header In Postman**

```text
Authorization: Bearer access_token_here
```

## **Interview Answer**

"Postman is used to manually test APIs. We can send requests, pass headers and
JSON body, check responses, and save API collections for the team."

## **Done Checklist**

- [ ] I know custom success response
- [ ] I know custom error response
- [ ] I can run API tests
- [ ] I can test JWT APIs in Postman

