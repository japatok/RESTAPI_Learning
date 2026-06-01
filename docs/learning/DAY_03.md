# Day 3 - Django REST Framework Setup And Project Structure

Today your goal is to understand **where code lives** in a Django REST project.

Open:

```text
projects/employee_management_api/
```

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Is Django REST Framework?**

🟩 ANSWER

## **Definition**

**Django REST Framework**, also called **DRF**, is a toolkit for building REST
APIs using Django.

## **Why We Use DRF**

- It converts Django models into JSON APIs
- It gives serializers
- It gives API views
- It gives authentication support
- It gives permissions
- It gives pagination, filtering, and browsable API

## **Interview Answer**

"Django REST Framework is a powerful toolkit built on top of Django for
creating REST APIs. It provides serializers, views, authentication,
permissions, pagination, and many features needed for production APIs."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Is The Folder Structure Of A DRF Project?**

🟩 ANSWER

## **Project Structure**

```text
employee_management_api/
├── manage.py
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── core/
│   ├── responses.py
│   ├── exceptions.py
│   └── pagination.py
└── employees/
    ├── models.py
    ├── serializers.py
    ├── views.py
    ├── urls.py
    ├── permissions.py
    ├── admin.py
    ├── tests.py
    ├── middleware.py
    ├── signals.py
    └── tasks.py
```

## **Explanation**

- **manage.py** runs Django commands
- **settings.py** stores project configuration
- **urls.py** maps URLs to views
- **models.py** defines database tables
- **serializers.py** converts data between model and JSON
- **views.py** handles API logic
- **permissions.py** controls access
- **tests.py** checks API behavior

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **How Do You Install DRF?**

🟩 ANSWER

## **Commands**

```powershell
python -m venv env
.\env\Scripts\activate
pip install -r requirements.txt
```

## **Important Packages**

- **Django**: Web framework
- **djangorestframework**: REST API toolkit
- **djangorestframework-simplejwt**: JWT authentication
- **django-filter**: Filtering support
- **drf-spectacular**: Swagger documentation
- **psycopg**: PostgreSQL driver

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **How Is DRF Added In Settings?**

🟩 ANSWER

## **Code**

```python
INSTALLED_APPS = [
    "rest_framework",  # Adds Django REST Framework
    "rest_framework.authtoken",  # Adds token authentication table
    "django_filters",  # Adds filtering support
    "drf_spectacular",  # Adds Swagger/OpenAPI docs
    "employees.apps.EmployeesConfig",  # Adds employees app
]
```

## **Why This Code Is Written**

- Django only knows installed apps
- DRF features work after adding `rest_framework`
- Token authentication needs `rest_framework.authtoken`
- Filtering needs `django_filters`

## **Interview Answer**

"To use DRF, we install the package and add `rest_framework` in
`INSTALLED_APPS`. Then we configure authentication, permissions, pagination,
and filtering inside the `REST_FRAMEWORK` setting."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Is The DRF Request Flow?**

🟩 ANSWER

## **Workflow**

```text
Client sends request
        ↓
Django checks URL
        ↓
View or ViewSet runs
        ↓
Serializer validates or converts data
        ↓
Model talks to database
        ↓
DRF returns JSON response
```

## **Interview Answer**

"The request first reaches Django URLs. The URL sends it to a view or ViewSet.
The view uses serializer for validation or conversion. The model interacts with
the database, and DRF returns JSON response with a status code."

## **Done Checklist**

- [ ] I opened `projects/employee_management_api`
- [ ] I know what `models.py`, `serializers.py`, and `views.py` do
- [ ] I can explain DRF request flow

