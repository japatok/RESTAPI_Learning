import json  # Used to convert Python dictionaries into JSON strings.


print("Day 3: Parameters and JSON")
print("--------------------------")

# Path parameter example: employee_id comes from the URL path.
employee_id = 10
path_url = f"/api/employees/{employee_id}/"

# Query parameters example: filters come after the question mark.
query_url = "/api/employees/?department=Engineering&ordering=-salary"

# Request body example: JSON data sent by client during POST or PATCH.
request_body = {
    "name": "Amit Verma",
    "email": "amit@example.com",
    "department": "Engineering",
    "salary": "85000.00",
}

print("Path parameter URL:", path_url)
print("Query parameter URL:", query_url)
print()
print("JSON request body:")
print(json.dumps(request_body, indent=4))

