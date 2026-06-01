import json  # json helps Python convert data into JSON text.


print("Day 1: API Basics")
print("-----------------")

# In real life, this request can come from a mobile app, website, or Postman.
request = {
    "method": "GET",  # The client wants to read data.
    "url": "/api/employees/1/",  # The client wants employee with id 1.
    "headers": {"Accept": "application/json"},  # The client wants JSON response.
}

# This dictionary represents data that usually comes from the database.
employee = {
    "id": 1,  # Unique database id.
    "name": "Priya Sharma",  # Employee name.
    "department": "Engineering",  # Employee department.
    "is_active": True,  # Boolean value used by APIs.
}

# This response is what a backend API sends back to the client.
response = {
    "status_code": 200,  # 200 means the request was successful.
    "message": "Employee fetched successfully",  # Human-friendly message.
    "data": employee,  # Actual response data.
}

print("Request:")
print(json.dumps(request, indent=4))  # Converts Python dictionary to readable JSON.

print()
print("Response:")
print(json.dumps(response, indent=4))  # Shows API response like Postman output.

