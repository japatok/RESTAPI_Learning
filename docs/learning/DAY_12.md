# Day 12 - File Upload API And Media Handling

Today your goal is to understand file upload APIs.

Open:

```text
projects/employee_management_api/employees/models.py
projects/employee_management_api/employees/views.py
projects/employee_management_api/config/settings.py
```

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Is A File Upload API?**

🟩 ANSWER

## **Definition**

A file upload API allows the client to send files like images, PDFs, resumes,
or documents to the backend.

## **Real Project Usage**

- Upload employee documents
- Upload product images
- Upload user profile photo
- Upload invoices
- Upload resumes

## **Request Type**

File uploads usually use:

```text
multipart/form-data
```

## **Interview Answer**

"A file upload API accepts files from the client using multipart form data. In
Django, uploaded files are usually stored in the media folder or cloud storage,
and the file path is saved in the database."

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **How Is File Stored In Django Model?**

🟩 ANSWER

## **Code**

```python
class EmployeeDocument(models.Model):  # Table for employee files
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)  # Connects file to employee
    file = models.FileField(upload_to="employee_documents/")  # Saves file path
    uploaded_at = models.DateTimeField(auto_now_add=True)  # Saves upload time
```

## **Why This Code Is Written**

- Database stores file path, not usually the full file content
- File is saved inside media storage
- `upload_to` decides folder path

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **How Does APIView Handle File Upload?**

🟩 ANSWER

## **Code**

```python
class EmployeeDocumentUploadAPIView(APIView):  # File upload endpoint
    parser_classes = [MultiPartParser, FormParser]  # Allows file upload request
    permission_classes = [IsAuthenticated]  # Only logged-in users can upload

    def post(self, request):  # Handles POST upload
        serializer = EmployeeDocumentSerializer(data=request.data)  # Reads form data and file
        if serializer.is_valid():  # Validates file and fields
            document = serializer.save()  # Saves file and database row
            return Response(EmployeeDocumentSerializer(document).data, status=201)  # Sends response
        return Response(serializer.errors, status=400)  # Sends validation errors
```

## **Status Codes**

- **201 Created**: File uploaded successfully
- **400 Bad Request**: File missing or invalid
- **401 Unauthorized**: Token missing

━━━━━━━━━━━━━━━━━━━

🟦 QUESTION

# **What Are MEDIA_URL And MEDIA_ROOT?**

🟩 ANSWER

## **Code**

```python
MEDIA_URL = "media/"  # URL prefix for uploaded files
MEDIA_ROOT = BASE_DIR / "media"  # Folder where files are stored
```

## **Interview Answer**

"MEDIA_ROOT is the filesystem location where uploaded files are stored.
MEDIA_URL is the URL prefix used to access those files during development."

## **Best Practices**

- Validate file size
- Validate file type
- Protect private files
- Use cloud storage in production
- Do not allow dangerous file extensions

## **Done Checklist**

- [ ] I know multipart/form-data
- [ ] I know FileField
- [ ] I know MEDIA_URL and MEDIA_ROOT
- [ ] I know file upload status codes

