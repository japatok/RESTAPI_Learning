# Day 5 - Serializers, Validation, Request Data, Response Data

Today your goal is to understand the most important DRF concept:
**serializers**.

Open:

```text
projects/employee_management_api/employees/serializers.py
```

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Is A Serializer?**

🟩 ANSWER

## **Definition**

A **serializer** converts complex data like Django model objects into JSON.

It also validates incoming JSON before saving it to the database.

## **Two Main Jobs**

- **Serialization**: Model object to JSON
- **Deserialization**: JSON to validated Python data

## **Workflow**

```text
Database model object
        ↓
Serializer
        ↓
JSON response
```

```text
JSON request body
        ↓
Serializer validation
        ↓
Model save
        ↓
Database row
```

## **Interview Answer**

"A serializer converts Django model objects into JSON and validates incoming
JSON data before saving it to the database. It is one of the most important
parts of Django REST Framework."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Is ModelSerializer?**

🟩 ANSWER

## **Definition**

`ModelSerializer` automatically creates serializer fields from a Django model.

## **Code**

```python
class EmployeeSerializer(serializers.ModelSerializer):  # Connects serializer with model
    class Meta:  # Stores serializer configuration
        model = Employee  # Uses Employee model
        fields = "__all__"  # Includes all model fields
```

## **Why This Code Is Written**

- It avoids writing every field manually
- It knows model field types
- It creates basic validation automatically

## **Interview Answer**

"ModelSerializer is a DRF serializer that automatically creates fields based
on a Django model. It reduces repeated code and is commonly used for CRUD APIs."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **How Does Serializer Validation Work?**

🟩 ANSWER

## **Code**

```python
def validate_salary(self, value):  # Runs validation for salary field
    if value <= 0:  # Checks invalid salary
        raise serializers.ValidationError("Salary must be greater than zero.")  # Sends 400 error
    return value  # Returns valid salary
```

## **Why This Code Is Written**

- API should not accept wrong business data
- Invalid data should return **400 Bad Request**
- Validation keeps database clean

## **Example Bad Request**

```json
{
  "salary": "-1000"
}
```

## **Example Error Response**

```json
{
  "success": false,
  "message": "Request failed",
  "errors": {
    "salary": [
      "Salary must be greater than zero."
    ]
  }
}
```

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Is many=True?**

🟩 ANSWER

## **Definition**

`many=True` tells serializer that we are converting a **list of objects**.

## **Example**

```python
employees = Employee.objects.all()  # Gets many employees
serializer = EmployeeSerializer(employees, many=True)  # Converts list to JSON
return Response(serializer.data)  # Sends JSON list
```

## **Common Mistake**

Using serializer without `many=True` for a list causes an error.

## **Interview Answer**

"We use `many=True` when serializing multiple model objects, like a queryset.
For a single object, `many=True` is not needed."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **Day 5 Interview Practice**

🟩 ANSWER

## **Questions**

- What is a serializer?
- What is ModelSerializer?
- What is validation?
- What is `serializer.is_valid()`?
- What is `serializer.save()`?
- When do we use `many=True`?

## **Strong Answer**

"In DRF, serializers convert model objects into JSON and validate JSON request
data. `is_valid()` checks the data, `errors` gives validation errors, and
`save()` creates or updates the database record."

## **Done Checklist**

- [ ] I opened `serializers.py`
- [ ] I can explain serialization and deserialization
- [ ] I know why validation returns 400
- [ ] I understand `many=True`

