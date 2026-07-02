# Visitor Management System

A complete Visitor Management System built using **FastAPI**, **SQLAlchemy**, **SQLite**, and **JWT Authentication**. This application allows an organization to manage visitors, schedule visits, generate reports, and control access using role-based authentication.

---

# Features

- JWT Authentication
- Role-Based Authorization (Admin & Receptionist)
- Visitor Management (CRUD)
- Visit Scheduling
- Search Visitors
- Filter Visits by Date & Status
- Today's Visitors
- Pagination
- Dashboard Reports
- Default Admin Creation
- SQLite Database
- Swagger API Documentation

---

# Tech Stack

- Python 3.9+
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- JWT Authentication
- Uvicorn

---

# Project Structure

```
app/
│
├── models/
│      models.py
│
├── routes/
│      auth.py
│      visitor.py
│      visit.py
│      report.py
│
├── schemas/
│      auth.py
│      visitor.py
│      visit.py
│
├── services/
│      auth_service.py
│      visitor_service.py
│      visit_service.py
│      report_service.py
│
├── utils/
│      auth.py
│
├── db.py
│
└── main.py
```

---

# Installation

## 1. Clone Repository

```bash
git clone <repository_url>
```

```bash
cd Visitor_Management_System
```

---

## 2. Create Virtual Environment

Windows

```bash
python -m venv .venv
```

Activate

```bash
.venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Run the Application

```bash
uvicorn app.main:app --reload
```

Server

```
http://127.0.0.1:8000
```

---

# API Documentation

Swagger UI

```
http://127.0.0.1:8000/docs
```

ReDoc

```
http://127.0.0.1:8000/redoc
```

---

# Default Admin

The application automatically creates a default admin account during startup.

Email

```
admin@gmail.com
```

Password

```
admin123
```

Role

```
Admin
```

---

# Authentication Flow

1. Login using the default admin account.
2. Copy the generated JWT access token.
3. Authorize Swagger or Postman using:

```
Bearer <access_token>
```

4. Register Receptionist accounts.
5. Login as Receptionist.
6. Manage Visitors and Visits.

---

# Roles

## Admin

- Register Receptionists
- Manage Visitors
- Manage Visits
- View Reports

## Receptionist

- Login
- Manage Visitors
- Manage Visit Records
- View Reports

---

# API Endpoints

## Authentication

| Method | Endpoint |
|----------|----------------|
| POST | /auth/login |
| POST | /auth/register |

---

## Visitor APIs

| Method | Endpoint |
|----------|----------------------|
| POST | /visitors |
| GET | /visitors |
| GET | /visitors/{visitor_id} |
| PUT | /visitors/{visitor_id} |
| DELETE | /visitors/{visitor_id} |

---

## Visit APIs

| Method | Endpoint |
|----------|----------------|
| POST | /visits |
| GET | /visits |
| GET | /visits/{visit_id} |
| PUT | /visits/{visit_id} |

---

## Report APIs

| Method | Endpoint |
|----------|-------------------------|
| GET | /reports/dashboard |

---

# Business Rules

- Email must be unique.
- Phone number must be unique and valid.
- One visitor can have multiple visits.
- One active visit is allowed per visitor.
- Check-out time must be greater than check-in time.
- A visitor cannot check out before checking in.
- Search visitors by name or phone.
- Filter visits by date.
- Filter visits by status.
- View today's visitors.
- Pagination supported using page and limit.

---

# Sample Login

Admin

```json
{
    "email":"admin@gmail.com",
    "password":"admin123"
}
```

Receptionist

```json
{
    "email":"reception1@gmail.com",
    "password":"password123"
}
```

---

# Testing

The APIs can be tested using:

- Swagger UI
- Postman

---

# Future Improvements

- Email Notifications
- Excel/PDF Report Export
- Audit Logs


