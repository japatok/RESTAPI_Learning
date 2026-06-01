# Day 10 - Permissions And Ownership Rules

Today your goal is to control **who can access what**.

Open:

```text
projects/employee_management_api/employees/permissions.py
```

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Are Permissions In DRF?**

🟩 ANSWER

## **Definition**

Permissions decide whether a user can access an API.

Authentication checks **who the user is**.

Permission checks **what the user can do**.

## **Common Permission Classes**

- `AllowAny`: Everyone can access
- `IsAuthenticated`: Only logged-in users
- `IsAdminUser`: Only admin users
- `IsAuthenticatedOrReadOnly`: Anyone can read, login required to write

## **Interview Answer**

"Permissions in DRF control access to APIs. They decide whether the current
user is allowed to perform an action like read, create, update, or delete."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **How Do You Add Permission To A View?**

🟩 ANSWER

## **Code**

```python
class EmployeeViewSet(viewsets.ModelViewSet):  # Employee CRUD API
    permission_classes = [IsAuthenticated]  # Only logged-in users can access
```

## **Why This Code Is Written**

- Protects private employee data
- Blocks anonymous users
- Returns **401 Unauthorized** if token is missing

## **Interview Answer**

"We add permissions using `permission_classes` on a view or ViewSet. For
example, `IsAuthenticated` allows only logged-in users to access the API."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Is Object-Level Permission?**

🟩 ANSWER

## **Definition**

Object-level permission checks access for a specific database object.

Example:

- User can edit only employee records created by that user
- User can view many objects but update only owned objects

## **Code**

```python
class IsCreatorOrReadOnly(BasePermission):  # Custom permission class
    def has_object_permission(self, request, view, obj):  # Runs for one object
        if request.method in SAFE_METHODS:  # GET, HEAD, OPTIONS
            return True  # Read is allowed

        return obj.created_by == request.user  # Only creator can edit/delete
```

## **Interview Answer**

"Object-level permissions check access for a specific object. For example, a
user may be allowed to edit only the records that they created."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **401 Vs 403**

🟩 ANSWER

## **401 Unauthorized**

The user is not authenticated.

Example:

- Missing token
- Invalid token
- Not logged in

## **403 Forbidden**

The user is authenticated but not allowed.

Example:

- Normal user trying admin action
- User trying to edit another user's record

## **Interview Answer**

"401 means authentication is missing or invalid. 403 means the user is
authenticated but does not have permission to perform the action."

## **Done Checklist**

- [ ] I know common DRF permission classes
- [ ] I know custom permission class
- [ ] I can explain object-level permission
- [ ] I can explain 401 vs 403

