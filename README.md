# REST API Learning - Python Django REST Framework

This repository is a **15-day interview preparation course** for becoming a
Python Django REST API Developer.

It is written for a beginner who wants to learn by opening files in VS Code,
reading slowly, running examples, and pushing the work to GitHub.

## Folder Structure

```text
RestAPI_Learning/
+-- docs/
|   +-- learning/
|   |   +-- DAY_01.md
|   |   +-- DAY_02.md
|   |   +-- ... DAY_15.md
|   +-- interview/
|       +-- REST_API_INTERVIEW_CHEATSHEET.md
+-- learning/
|   +-- day_01_api_basics.py
|   +-- day_02_http_methods.py
|   +-- day_03_parameters_and_json.py
+-- projects/
|   +-- employee_management_api/
|       +-- manage.py
|       +-- config/
|       +-- core/
|       +-- employees/
+-- postman/
|   +-- Employee_Management_API.postman_collection.json
+-- .env.example
+-- requirements.txt
+-- README.md
```

## 15-Day Roadmap

- **Day 1**: API, REST API, HTTP, JSON, request and response
- **Day 2**: HTTP methods, status codes, headers, parameters
- **Day 3**: Django REST Framework setup and project structure
- **Day 4**: Models, migrations, PostgreSQL, admin, database flow
- **Day 5**: Serializers, validation, request data, response data
- **Day 6**: APIView CRUD APIs
- **Day 7**: Generic views and mixins
- **Day 8**: ViewSets and routers
- **Day 9**: Authentication, authorization, token auth, JWT, session auth
- **Day 10**: Permissions and ownership rules
- **Day 11**: Pagination, filtering, searching, ordering
- **Day 12**: File upload APIs and media handling
- **Day 13**: Exception handling, custom response, API testing, Postman
- **Day 14**: Throttling, versioning, Swagger, middleware, signals
- **Day 15**: Caching, Redis, Celery, deployment, production security

## How To Study

1. Open one day file from `docs/learning/`.
2. Read the **question and answer** sections.
3. Open the matching code files when the day asks you to.
4. Run small Python examples from the `learning/` folder.
5. Build the Django project from `projects/employee_management_api/`.
6. Revise the cheat sheet before interviews.

## Run The Simple Python Examples

```powershell
python .\learning\day_01_api_basics.py
python .\learning\day_02_http_methods.py
python .\learning\day_03_parameters_and_json.py
```

## Create Virtual Environment

```powershell
python -m venv env
.\env\Scripts\activate
pip install -r requirements.txt
```

If your system uses the Python launcher, replace `python` with `py`.

## Run The Django REST API Project

```powershell
cd .\projects\employee_management_api
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/api/employees/
http://127.0.0.1:8000/api/docs/
```

## Add To GitHub

```powershell
git status
git add .
git commit -m "Add 15-day Django REST API learning roadmap"
git branch -M main
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
```

## Interview Rule

Do not memorize only definitions.

For every topic, learn:

- **What it is**
- **Why it is used**
- **Where it is written in Django**
- **How request goes from URL to view to serializer to database**
- **What response and status code should come back**
