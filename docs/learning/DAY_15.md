# Day 15 - Caching, Redis, Celery, Deployment, Production Security

Today your goal is to connect REST API learning with real production backend
development.

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Is Caching?**

🟩 ANSWER

## **Definition**

Caching means storing frequently used data temporarily so the API can return it
faster next time.

## **Why Caching Is Used**

- Faster API responses
- Less database load
- Better user experience
- Useful for repeated list APIs

## **Code**

```python
cache_key = "employee_list"  # Unique cache key
cached_data = cache.get(cache_key)  # Tries to get data from cache

if cached_data:  # Checks if cache has data
    return cached_data  # Returns cached response

cache.set(cache_key, response, timeout=60)  # Stores response for 60 seconds
```

## **Interview Answer**

"Caching stores frequently used data temporarily so repeated requests can be
served faster without hitting the database every time."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Is Redis?**

🟩 ANSWER

## **Definition**

Redis is an in-memory data store commonly used for caching and background job
queues.

## **Real Project Usage**

- Cache API responses
- Store Celery queue messages
- Rate limiting
- Temporary tokens
- Session storage

## **Interview Answer**

"Redis is a fast in-memory data store. In Django projects, it is commonly used
for caching, Celery broker, sessions, and rate limiting."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Is Celery?**

🟩 ANSWER

## **Definition**

Celery runs background tasks outside the main request-response cycle.

## **Why Celery Is Used**

Some tasks are slow:

- Sending emails
- Generating reports
- Processing uploaded files
- Sending notifications

These should not make the user wait.

## **Code**

```python
@shared_task  # Marks function as Celery background task
def send_employee_welcome_email(employee_id):  # Task function
    print(f"Sending welcome email for employee id {employee_id}")  # Placeholder logic
    return True  # Task result
```

## **Interview Answer**

"Celery is used to run background tasks like sending emails or processing
files. It works with a broker like Redis so slow tasks do not block API
responses."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **How Do You Deploy A Django REST API?**

🟩 ANSWER

## **Basic Deployment Flow**

```text
Code pushed to GitHub
        ↓
Server pulls code
        ↓
Install dependencies
        ↓
Set environment variables
        ↓
Run migrations
        ↓
Collect static files
        ↓
Run Gunicorn
        ↓
Nginx exposes API
```

## **Common Production Commands**

```powershell
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic
gunicorn config.wsgi:application
```

## **Interview Answer**

"For deployment, we install dependencies, configure environment variables,
connect PostgreSQL, run migrations, collect static files, and run Django using
Gunicorn behind Nginx."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **Production API Best Practices**

🟩 ANSWER

## **Best Practices**

- Use **PostgreSQL** in production
- Set **DEBUG=False**
- Keep **SECRET_KEY** in environment variables
- Use proper **ALLOWED_HOSTS**
- Use **HTTPS**
- Validate all input with serializers
- Use permissions on private APIs
- Use pagination on list APIs
- Use throttling on public APIs
- Log errors
- Write tests
- Use Swagger documentation
- Never expose raw stack traces

## **Security Best Practices**

- Do not store passwords in plain text
- Do not commit `.env` files
- Use JWT carefully
- Keep tokens short-lived
- Use refresh tokens securely
- Protect file upload endpoints
- Validate file type and size
- Use CORS settings carefully

## **Final Interview Answer**

"For production APIs, I focus on security, performance, and maintainability. I
use PostgreSQL, environment variables, DEBUG=False, JWT or proper
authentication, permissions, pagination, throttling, validation, logging,
testing, Swagger docs, and secure deployment with HTTPS."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **15-Day Final Revision**

🟩 ANSWER

## **You Should Be Able To Explain**

- API and REST API
- REST vs SOAP
- HTTP methods
- Status codes
- Request, response, headers, JSON
- Path and query parameters
- Models and migrations
- Serializers and validation
- APIView, Generic Views, ViewSets, Routers
- Authentication and authorization
- JWT, Token, Session auth
- Permissions and object ownership
- Pagination, filtering, searching, ordering
- File upload
- Exception handling and custom response
- Postman and API testing
- Throttling and versioning
- Swagger documentation
- Middleware and signals
- Caching, Redis, Celery
- Deployment and production security

## **Done Checklist**

- [ ] I completed all 15 days
- [ ] I can explain CRUD request flow
- [ ] I can run the employee API project
- [ ] I can test APIs in Postman
- [ ] I can explain this project in an interview

