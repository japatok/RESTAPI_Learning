# Day 11 - Pagination, Filtering, Searching, Ordering

Today your goal is to make list APIs usable in real projects.

Open:

```text
projects/employee_management_api/core/pagination.py
projects/employee_management_api/employees/views.py
```

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Is Pagination?**

🟩 ANSWER

## **Definition**

Pagination means returning data in small pages instead of sending all records
at once.

## **Why Pagination Is Needed**

- Faster response
- Less database load
- Better frontend performance
- Useful for large tables

## **Example URL**

```text
/api/employees/?page=2&page_size=10
```

## **Response Example**

```json
{
  "success": true,
  "count": 50,
  "next": "http://127.0.0.1:8000/api/employees/?page=3",
  "previous": "http://127.0.0.1:8000/api/employees/?page=1",
  "results": []
}
```

## **Interview Answer**

"Pagination divides large API results into smaller pages. It improves
performance and prevents sending too much data in one response."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **How Is Pagination Configured In DRF?**

🟩 ANSWER

## **Code**

```python
class StandardResultsSetPagination(PageNumberPagination):  # Custom pagination class
    page_size = 10  # Default items per page
    page_size_query_param = "page_size"  # Client can request page size
    max_page_size = 100  # Maximum allowed page size
```

## **Why This Code Is Written**

- Keeps response size controlled
- Allows frontend to request pages
- Prevents very large requests

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Is Filtering?**

🟩 ANSWER

## **Definition**

Filtering means returning only records that match exact conditions.

## **Example**

```text
/api/employees/?department=engineering&is_active=true
```

## **ViewSet Code**

```python
filterset_fields = ["department", "is_active"]  # Allows exact field filtering
```

## **Interview Answer**

"Filtering allows clients to get only records matching specific fields, like
employees from the engineering department."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **Searching Vs Ordering**

🟩 ANSWER

## **Searching**

Used for text search.

```text
/api/employees/?search=developer
```

```python
search_fields = ["name", "email", "designation"]  # Fields used by search
```

## **Ordering**

Used for sorting data.

```text
/api/employees/?ordering=-salary
```

```python
ordering_fields = ["salary", "joining_date", "created_at"]  # Fields allowed for sorting
```

## **Interview Answer**

"Filtering checks exact field values, searching performs text search, and
ordering sorts the result by fields like salary or created date."

## **Done Checklist**

- [ ] I know why pagination is needed
- [ ] I know filtering vs searching
- [ ] I know `ordering=-salary`
- [ ] I can explain list API performance

