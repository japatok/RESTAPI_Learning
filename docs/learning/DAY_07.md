# Day 7 - Generic Views And Mixins

Today your goal is to write less code using **generic views**.

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Are Generic Views?**

🟩 ANSWER

## **Definition**

Generic views are DRF views that already know common API patterns.

They reduce repeated code for CRUD APIs.

## **Common Generic Views**

- `ListAPIView`: GET list
- `CreateAPIView`: POST create
- `RetrieveAPIView`: GET one object
- `UpdateAPIView`: PUT/PATCH update
- `DestroyAPIView`: DELETE object
- `ListCreateAPIView`: GET list + POST create
- `RetrieveUpdateDestroyAPIView`: GET one + update + delete

## **Interview Answer**

"Generic views are DRF class-based views that provide common CRUD behavior.
They reduce boilerplate because DRF already implements list, create, retrieve,
update, and delete logic."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **Generic View Example**

🟩 ANSWER

## **Code**

```python
class EmployeeListCreateView(generics.ListCreateAPIView):  # GET list and POST create
    queryset = Employee.objects.all()  # Database records used by the view
    serializer_class = EmployeeSerializer  # Serializer used for input and output
```

## **Why This Code Is Written**

- `ListCreateAPIView` already has GET and POST behavior
- `queryset` tells DRF where to get data
- `serializer_class` tells DRF how to convert and validate data

## **Interview Answer**

"In generic views, we mainly provide queryset and serializer_class. DRF uses
them to perform standard operations like list and create automatically."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Are Mixins?**

🟩 ANSWER

## **Definition**

Mixins are reusable classes that add one specific behavior.

## **Common Mixins**

- `ListModelMixin`
- `CreateModelMixin`
- `RetrieveModelMixin`
- `UpdateModelMixin`
- `DestroyModelMixin`

## **Example**

```python
class EmployeeMixinView(
    mixins.ListModelMixin,  # Adds list behavior
    mixins.CreateModelMixin,  # Adds create behavior
    generics.GenericAPIView  # Base generic API view
):
    queryset = Employee.objects.all()  # Data source
    serializer_class = EmployeeSerializer  # Serializer class
```

## **Interview Answer**

"Mixins provide reusable pieces of CRUD behavior. Generic views are often built
using mixins internally."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **APIView Vs Generic Views**

🟩 ANSWER

## **APIView**

- More manual code
- More control
- Good for custom logic

## **Generic Views**

- Less code
- Good for standard CRUD
- Cleaner for common APIs

## **Interview Answer**

"APIView gives full control but needs more code. Generic views reduce
boilerplate and are better for standard CRUD APIs."

## **Done Checklist**

- [ ] I know generic views reduce code
- [ ] I can name `ListCreateAPIView`
- [ ] I know `queryset` and `serializer_class`
- [ ] I can compare APIView and generic views

