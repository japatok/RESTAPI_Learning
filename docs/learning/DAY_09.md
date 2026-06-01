# Day 9 - Authentication, Authorization, Token Auth, JWT, Session Auth

Today your goal is to understand login and security basics for APIs.

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **Authentication Vs Authorization**

🟩 ANSWER

## **Authentication**

Authentication answers:

**Who are you?**

Example:

- Username and password
- Token
- JWT
- Session cookie

## **Authorization**

Authorization answers:

**What are you allowed to do?**

Example:

- Normal user can read
- HR user can create employee
- Admin can delete records

## **Interview Answer**

"Authentication verifies the identity of the user. Authorization checks what
the authenticated user is allowed to access or modify."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Is Session Authentication?**

🟩 ANSWER

## **Definition**

Session authentication stores login information on the server and uses a
session cookie in the browser.

## **Real Project Usage**

Useful for:

- Django admin
- Browser-based apps
- DRF browsable API

## **Interview Answer**

"Session authentication is server-side authentication where Django stores the
session and the browser sends a session cookie with each request."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Is Token Authentication?**

🟩 ANSWER

## **Definition**

Token authentication gives one token to the user after login.

The client sends this token in the Authorization header.

## **Header Example**

```http
Authorization: Token your_token_here
```

## **DRF URL**

```text
POST /api/auth/token/
```

## **Interview Answer**

"Token authentication returns a token after login. The client sends that token
in the Authorization header for future requests."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Is JWT Authentication?**

🟩 ANSWER

## **Definition**

**JWT** means **JSON Web Token**.

JWT usually gives:

- **Access token**: Short-lived token used for API access
- **Refresh token**: Longer-lived token used to get a new access token

## **Header Example**

```http
Authorization: Bearer access_token_here
```

## **Project URLs**

```text
POST /api/auth/jwt/create/
POST /api/auth/jwt/refresh/
```

## **Login Request**

```json
{
  "username": "admin",
  "password": "admin123"
}
```

## **Login Response**

```json
{
  "refresh": "refresh_token_here",
  "access": "access_token_here"
}
```

## **Interview Answer**

"JWT authentication uses JSON Web Tokens. After login, the API returns access
and refresh tokens. The client sends the access token in the Authorization
header using Bearer token format."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **Where Is Authentication Configured In DRF?**

🟩 ANSWER

## **Code**

```python
REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework.authentication.SessionAuthentication",  # Browser session auth
        "rest_framework.authentication.TokenAuthentication",  # Token auth
        "rest_framework_simplejwt.authentication.JWTAuthentication",  # JWT auth
    ]
}
```

## **Common Mistakes**

- Forgetting `Authorization` header
- Using `Token` keyword for JWT
- Using `Bearer` keyword for DRF token auth
- Storing tokens insecurely

## **Done Checklist**

- [ ] I know authentication vs authorization
- [ ] I know Session, Token, and JWT auth
- [ ] I know JWT uses Bearer header
- [ ] I can explain access token vs refresh token

