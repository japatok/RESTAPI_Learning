print("Day 2: HTTP Methods")
print("-------------------")

# Each API endpoint should have a clear purpose.
api_actions = [
    ("GET", "/api/employees/", "Read all employees"),
    ("POST", "/api/employees/", "Create a new employee"),
    ("GET", "/api/employees/1/", "Read one employee"),
    ("PUT", "/api/employees/1/", "Replace full employee data"),
    ("PATCH", "/api/employees/1/", "Update only selected fields"),
    ("DELETE", "/api/employees/1/", "Delete one employee"),
]

for method, url, meaning in api_actions:
    print(method, url, "=>", meaning)

print()
print("Interview memory line:")
print("GET reads, POST creates, PUT replaces, PATCH partially updates, DELETE removes.")

