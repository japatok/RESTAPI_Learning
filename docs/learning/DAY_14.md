# Day 14 - Throttling, Versioning, Swagger, Middleware, Signals

Today your goal is to understand advanced DRF and Django backend topics that
interviewers often ask.

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Is Throttling?**

🟩 ANSWER

## **Definition**

Throttling limits how many API requests a user can make in a time period.

## **Why It Is Used**

- Prevent abuse
- Protect server resources
- Stop brute-force attacks
- Control API usage

## **Settings Example**

```python
REST_FRAMEWORK = {
    "DEFAULT_THROTTLE_CLASSES": [
        "rest_framework.throttling.AnonRateThrottle",  # Limits anonymous users
        "rest_framework.throttling.UserRateThrottle",  # Limits logged-in users
    ],
    "DEFAULT_THROTTLE_RATES": {
        "anon": "100/day",  # Anonymous users get 100 requests per day
        "user": "1000/day",  # Logged-in users get 1000 requests per day
    },
}
```

## **Interview Answer**

"Throttling limits API request rates. It protects the backend from abuse and
controls how many requests anonymous or authenticated users can make."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Is API Versioning?**

🟩 ANSWER

## **Definition**

API versioning allows us to change APIs without breaking old clients.

## **Examples**

```text
/api/v1/employees/
/api/v2/employees/
```

## **Why It Is Used**

- Mobile apps may still use old API
- Frontend migration takes time
- Breaking changes can be released safely

## **Interview Answer**

"API versioning allows us to maintain multiple versions of an API, such as v1
and v2, so old clients do not break when new changes are released."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Is Swagger Documentation?**

🟩 ANSWER

## **Definition**

Swagger is interactive API documentation.

It lets developers see endpoints, request bodies, responses, and test APIs from
the browser.

## **Project URL**

```text
http://127.0.0.1:8000/api/docs/
```

## **Interview Answer**

"Swagger provides interactive API documentation. It helps frontend developers,
testers, and backend developers understand and test API endpoints."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Is Middleware?**

🟩 ANSWER

## **Definition**

Middleware is code that runs before and after the view.

## **Code**

```python
class RequestLogMiddleware:  # Custom middleware class
    def __init__(self, get_response):  # Runs once when server starts
        self.get_response = get_response  # Stores next layer

    def __call__(self, request):  # Runs for every request
        response = self.get_response(request)  # Sends request to view
        return response  # Sends response back to client
```

## **Real Project Usage**

- Request logging
- Security checks
- Tenant detection
- Performance monitoring
- Custom headers

## **Interview Answer**

"Middleware is a layer that runs before and after the view. It is useful for
logging, security, request modification, and response modification."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Are Signals?**

🟩 ANSWER

## **Definition**

Signals allow some code to run automatically when something happens.

Example:

- After employee is created
- After user is saved
- Before object is deleted

## **Code**

```python
@receiver(post_save, sender=Employee)  # Runs after Employee save
def employee_created_or_updated(sender, instance, created, **kwargs):  # Signal function
    if created:  # Checks if new object was created
        print("New employee created")  # Runs create logic
```

## **Interview Answer**

"Signals allow Django to execute code automatically when events happen, such as
after a model object is saved or deleted."

## **Done Checklist**

- [ ] I know throttling
- [ ] I know API versioning
- [ ] I know Swagger
- [ ] I can explain middleware
- [ ] I can explain signals

