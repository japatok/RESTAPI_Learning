# Day 4 - Models, Migrations, PostgreSQL, Admin, Database Flow

Today your goal is to understand how Django APIs store data in a database.

Open:

```text
projects/employee_management_api/employees/models.py
```

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Is A Model In Django?**

🟩 ANSWER

## **Definition**

A **model** is a Python class that represents a database table.

Each model field becomes a database column.

## **Employee Model Example**

```python
class Employee(models.Model):  # Creates Employee database table
    name = models.CharField(max_length=100)  # Stores employee name
    email = models.EmailField(unique=True)  # Stores unique email
    department = models.CharField(max_length=30)  # Stores department
    salary = models.DecimalField(max_digits=10, decimal_places=2)  # Stores salary
```

## **Why This Code Is Written**

- We need a table to store employee data
- Django models let us write database structure in Python
- Django ORM converts Python code into SQL queries

## **Interview Answer**

"A Django model is a Python class that maps to a database table. Model fields
become database columns, and Django ORM uses the model to create, read, update,
and delete database records."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Are Migrations?**

🟩 ANSWER

## **Definition**

Migrations are files that tell Django how to create or change database tables.

## **Commands**

```powershell
python manage.py makemigrations
python manage.py migrate
```

## **Workflow**

```text
Change model
    ↓
makemigrations creates migration file
    ↓
migrate applies changes to database
```

## **Interview Answer**

"Migrations are Django's way of managing database schema changes. After
changing models, we run `makemigrations` to create migration files and
`migrate` to apply them to the database."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **How Does PostgreSQL Fit In Django APIs?**

🟩 ANSWER

## **Definition**

**PostgreSQL** is a production-level relational database.

It stores API data like users, employees, products, orders, and files metadata.

## **Settings Example**

```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",  # Uses PostgreSQL
        "NAME": "employee_api_db",  # Database name
        "USER": "postgres",  # Database username
        "PASSWORD": "postgres",  # Database password
        "HOST": "localhost",  # Database server
        "PORT": "5432",  # PostgreSQL port
    }
}
```

## **Real Project Usage**

Use PostgreSQL for:

- Reliable production data
- Relations between tables
- Transactions
- Indexing
- Large real-world applications

## **Interview Answer**

"PostgreSQL is commonly used with Django in production. Django connects to it
using the database settings, and the ORM converts model operations into SQL
queries."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Is Django Admin?**

🟩 ANSWER

## **Definition**

Django admin is a built-in dashboard for managing database records.

## **Code**

```python
@admin.register(Employee)  # Registers Employee model in admin
class EmployeeAdmin(admin.ModelAdmin):  # Customizes admin display
    list_display = ("id", "name", "email", "department")  # Shows columns
    search_fields = ("name", "email")  # Enables search
```

## **Real Project Usage**

Admin is useful for:

- Internal team data management
- Testing records quickly
- Checking uploaded files
- Debugging database state

## **Interview Answer**

"Django admin is a built-in interface for managing database records. We
register models in `admin.py` so admins can create, view, update, and delete
records from the browser."

## **Done Checklist**

- [ ] I know what a model is
- [ ] I know why migrations are needed
- [ ] I can explain Django ORM
- [ ] I know why PostgreSQL is used in production

