# Student Management System API

A complete, production-ready backend application built using **Django**, **Django REST Framework (DRF)**, and **SQLite**. 

This system handles student records with field validation, pagination, filtering, searching, ordering, token authentication, CORS support, environment variables configuration, and Swagger/OpenAPI documentation.

---

## Technical Stack
- **Framework**: Django 5.0.x & Django REST Framework 3.15.x
- **Database**: SQLite (default configuration)
- **API Documentation**: drf-spectacular (OpenAPI 3.0 & Swagger UI)
- **Authentication**: DRF Token Authentication
- **CORS Headers**: django-cors-headers
- **Filters**: django-filter

---

## Features

1. **Student Model**: Stores detailed fields with data constraints and timestamps.
2. **RESTful CRUD**: Clean implementations of GET, POST, PUT, PATCH, and DELETE.
3. **Robust Data Validation**:
   - Age must be between 18 and 60.
   - Name cannot be empty or whitespace-only.
   - Phone number must contain exactly 10 digits.
   - Email must be unique.
4. **Token Authentication**: Secure endpoints requiring a token header.
5. **CORS Support**: Configurable allowed origins via `.env`.
6. **Query Capabilities**:
   - Pagination (10 items per page).
   - Filtering by `department`.
   - Searching by student `name`.
   - Ordering by `created_at`.
7. **Swagger Documentation**: Live, interactive API docs.

---

## Project Structure

```text
student_management_system/
│
├── .env                  # Local secret keys & configurations
├── .env.example          # Template environment configurations
├── requirements.txt      # Python dependencies
├── db.sqlite3            # SQLite Database
├── manage.py             # Django entrypoint script
│
├── student_management_system/  # Core configurations
│   ├── __init__.py
│   ├── settings.py       # Load env settings, CORS, DRF, Swagger config
│   ├── urls.py           # Global URL routing (Swagger & App routes)
│   ├── wsgi.py
│   └── asgi.py
│
└── students/             # Students Application
    ├── __init__.py
    ├── admin.py          # Admin list view, filters, search settings
    ├── apps.py
    ├── models.py         # Student Model with validators
    ├── serializers.py    # DRF Serializers with custom validators
    ├── urls.py           # API Router registering ViewSets
    ├── views.py          # ModelViewSet with filters, search & auth
    └── tests.py          # 10 automated test cases (CRUD + validators)
```

---

## Setup & Running Guide

### 1. Clone/Open Project Directory
Open your terminal in the `student_management_system` directory.

### 2. Set Up Virtual Environment
```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment (Windows)
.venv\Scripts\activate

# Activate virtual environment (macOS/Linux)
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup Environment Variables
Copy `.env.example` to `.env` and configure your settings:
```bash
cp .env.example .env
```
Ensure `.env` contains:
```env
SECRET_KEY=your-django-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

### 5. Run Migrations
Create and apply database schema changes:
```bash
python manage.py migrate
```

### 6. Run Automated Tests
Execute the test suite containing 10 tests for validations and CRUD features:
```bash
python manage.py test
```

### 7. Create Superuser (Admin Portal)
```bash
python manage.py createsuperuser
```
Follow prompts to set username, email, and password. Access the admin dashboard at `http://127.0.0.1:8000/admin/`.

### 8. Run Development Server
```bash
python manage.py runserver
```
The server will start at `http://127.0.0.1:8000/`.

---

## API Documentation & Auth

### Swagger UI Docs
Once running, visit:
- **Swagger UI**: [http://127.0.0.1:8000/api/docs/](http://127.0.0.1:8000/api/docs/)
- **OpenAPI Schema**: [http://127.0.0.1:8000/api/schema/](http://127.0.0.1:8000/api/schema/)

### Authentication Flow
To perform API operations, obtain a token first.
- Send a `POST` request to `http://127.0.0.1:8000/api/token/` with payload `{"username": "your-username", "password": "your-password"}`.
- Attach the returned token to your API headers:
  `Authorization: Token <your_token_key>`

---

## API Request and Response Samples

### 1. Obtain Authentication Token
- **Request**: `POST /api/token/`
- **Body**:
```json
{
  "username": "admin",
  "password": "adminpassword"
}
```
- **Response**: `200 OK`
```json
{
  "token": "f4d4888d45b7334b8e55ef111ff85573d012d050"
}
```

### 2. Create Student
- **Request**: `POST /api/students/`
- **Headers**: `Authorization: Token f4d4888d45b7334b8e55ef111ff85573d012d050`
- **Body**:
```json
{
  "name": "Alice Smith",
  "age": 21,
  "email": "alice.smith@example.com",
  "department": "Computer Science",
  "phone": "9876543210",
  "address": "456 Oak Lane, Science City"
}
```
- **Response**: `201 Created`
```json
{
  "id": 2,
  "name": "Alice Smith",
  "age": 21,
  "email": "alice.smith@example.com",
  "department": "Computer Science",
  "phone": "9876543210",
  "address": "456 Oak Lane, Science City",
  "created_at": "2026-07-14T04:05:00.123456Z",
  "updated_at": "2026-07-14T04:05:00.123456Z"
}
```

### 3. List Students (With Pagination, Search, Filter & Order)
- **Request**: `GET /api/students/?department=Computer+Science&search=Alice&ordering=-created_at`
- **Headers**: `Authorization: Token f4d4888d45b7334b8e55ef111ff85573d012d050`
- **Response**: `200 OK`
```json
{
  "count": 1,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 2,
      "name": "Alice Smith",
      "age": 21,
      "email": "alice.smith@example.com",
      "department": "Computer Science",
      "phone": "9876543210",
      "address": "456 Oak Lane, Science City",
      "created_at": "2026-07-14T04:05:00.123456Z",
      "updated_at": "2026-07-14T04:05:00.123456Z"
    }
  ]
}
```

### 4. Retrieve Student
- **Request**: `GET /api/students/2/`
- **Headers**: `Authorization: Token f4d4888d45b7334b8e55ef111ff85573d012d050`
- **Response**: `200 OK`
```json
{
  "id": 2,
  "name": "Alice Smith",
  "age": 21,
  "email": "alice.smith@example.com",
  "department": "Computer Science",
  "phone": "9876543210",
  "address": "456 Oak Lane, Science City",
  "created_at": "2026-07-14T04:05:00.123456Z",
  "updated_at": "2026-07-14T04:05:00.123456Z"
}
```

### 5. Update Student
- **Request**: `PUT /api/students/2/`
- **Headers**: `Authorization: Token f4d4888d45b7334b8e55ef111ff85573d012d050`
- **Body**:
```json
{
  "name": "Alice M. Smith",
  "age": 22,
  "email": "alice.smith@example.com",
  "department": "Information Technology",
  "phone": "9876543210",
  "address": "789 Pine Rd, Tech City"
}
```
- **Response**: `200 OK`
```json
{
  "id": 2,
  "name": "Alice M. Smith",
  "age": 22,
  "email": "alice.smith@example.com",
  "department": "Information Technology",
  "phone": "9876543210",
  "address": "789 Pine Rd, Tech City",
  "created_at": "2026-07-14T04:05:00.123456Z",
  "updated_at": "2026-07-14T04:08:12.654321Z"
}
```

### 6. Delete Student
- **Request**: `DELETE /api/students/2/`
- **Headers**: `Authorization: Token f4d4888d45b7334b8e55ef111ff85573d012d050`
- **Response**: `204 No Content`

### 7. Validation Error Examples
- **Request (Invalid Age & Phone)**: `POST /api/students/`
- **Body**:
```json
{
  "name": "Bob",
  "age": 17,
  "email": "bob@example.com",
  "department": "Physics",
  "phone": "12345",
  "address": "Science Lab"
}
```
- **Response**: `400 Bad Request`
```json
{
  "age": [
    "Age should be between 18 and 60."
  ],
  "phone": [
    "Phone should contain exactly 10 digits."
  ]
}
```
# student-management-system-api
