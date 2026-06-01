# Day 6 - APIView CRUD APIs

Today your goal is to understand CRUD manually using **APIView**.

Open:

```text
projects/employee_management_api/employees/views.py
```

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Is APIView?**

🟩 ANSWER

## **Definition**

`APIView` is a DRF class that lets you write API logic method by method.

You manually write:

- `get()`
- `post()`
- `put()`
- `patch()`
- `delete()`

## **Why Use APIView?**

- Good for learning request flow
- Good when logic is custom
- Gives full control

## **Interview Answer**

"APIView is a class-based view in DRF where we manually define methods like
get, post, put, patch, and delete. It gives more control but requires more
code compared to generic views or ViewSets."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **How Do You Write A GET API With APIView?**

🟩 ANSWER

## **Code**

```python
class EmployeeAPIViewExample(APIView):  # Creates APIView class
    permission_classes = [IsAuthenticated]  # Only logged-in users can access

    def get(self, request):  # Handles GET request
        employees = Employee.objects.all()  # Reads employees from database
        serializer = EmployeeSerializer(employees, many=True)  # Converts queryset to JSON
        return Response(serializer.data, status=200)  # Sends JSON response
```

## **Why This Code Is Written**

- `get()` runs for GET requests
- ORM reads database records
- Serializer converts records into JSON
- Response sends data to client

## **Status Code**

- **200 OK** for successful GET request

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **How Do You Write A POST API With APIView?**

🟩 ANSWER

## **Code**

```python
def post(self, request):  # Handles POST request
    serializer = EmployeeSerializer(data=request.data)  # Takes JSON from client

    if serializer.is_valid():  # Validates JSON data
        serializer.save()  # Saves data to database
        return Response(serializer.data, status=201)  # Sends created object

    return Response(serializer.errors, status=400)  # Sends validation errors
```

## **Why This Code Is Written**

- `request.data` contains JSON body
- `is_valid()` checks validation
- `save()` creates database row
- Invalid data returns **400 Bad Request**

## **Interview Answer**

"In APIView POST, we pass request data to the serializer, call `is_valid()`,
save the object if valid, and return 201 Created. If validation fails, we
return serializer errors with 400 Bad Request."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **CRUD Meaning In APIs**

🟩 ANSWER

## **CRUD**

- **Create**: POST
- **Read**: GET
- **Update**: PUT or PATCH
- **Delete**: DELETE

## **Employee CRUD URLs**

```text
POST    /api/employees/      -> Create
GET     /api/employees/      -> Read list
GET     /api/employees/1/    -> Read one
PUT     /api/employees/1/    -> Full update
PATCH   /api/employees/1/    -> Partial update
DELETE  /api/employees/1/    -> Delete
```

## **Common Mistakes**

- Forgetting `many=True` for list response
- Returning wrong status code
- Saving data without `is_valid()`
- Not handling 404 when object does not exist

## **Done Checklist**

- [ ] I know what APIView is
- [ ] I can explain `request.data`
- [ ] I can explain `serializer.is_valid()`
- [ ] I can map CRUD to HTTP methods

