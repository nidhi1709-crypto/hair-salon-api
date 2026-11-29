# Hair Salon Management System

## Project Overview

The Hair Salon Management System is a backend application developed using FastAPI and PostgreSQL. It helps manage salon operations through different modules.

## Technology Stack

- Python 3.13
- FastAPI
- PostgreSQL (Supabase)
- SQLAlchemy
- Alembic
- Pydantic
- Pytest
- Supabase Storage

## Group 2 Modules

### 1. Settings

Manages salon business and branch settings.

Features:
- Business settings
- Branch settings
- Branch working hours
- Holidays
- Branch amenities
- Branch photos with Supabase Storage

### 2. Team Shifts & Leave

Manages staff scheduling, attendance, and leave requests.

Features:
- Staff shifts
- Attendance records
- Leave requests
- Shift and attendance validation
- Leave status management

### 3. Reviews

Manages customer reviews and ratings.

Features:
- Create customer reviews
- View and filter reviews
- Update reviews
- Publish, hide, or keep reviews pending
- One review per appointment
- Rating validation (1–5)

## Project Structure

```text
hair-salon-api/
├── app/
│   ├── api/
│   │   └── routes/
│   ├── database/
│   ├── models/
│   ├── schemas/
│   └── services/
├── migrations/
├── tests/
├── .gitignore
├── alembic.ini
├── requirements.txt
└── README.md
```

## Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/nidhi1709-crypto/hair-salon-api.git
cd hair-salon-api
```

### 2. Create Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate Virtual Environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root:

```env
DATABASE_URL=your_postgresql_connection_string
SUPABASE_URL=your_supabase_project_url
SUPABASE_KEY=your_supabase_secret_key
```

Never upload `.env` or secret keys to GitHub.

### 6. Run Database Migrations

```bash
alembic upgrade head
```

### 7. Start FastAPI Server

```bash
uvicorn app.main:app --reload
```

## API Documentation

After starting the server:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Running Tests

Run all automated tests:

```bash
python -m pytest -v
```

## Current Progress

### Settings Module
- Six database tables created.
- SQLAlchemy models implemented.
- Pydantic schemas implemented.
- CRUD APIs implemented.
- Supabase Storage photo upload integrated.
- Database migration generated and applied.
- API tests completed.

### Team Shifts & Leave Module
- Staff shifts table and CRUD APIs completed.
- Attendance table and CRUD APIs completed.
- Leave requests table and CRUD APIs completed.
- Validation and duplicate-record handling implemented.
- Database migration generated and applied.
- Automated tests completed.

### Reviews Module
- Reviews database table created.
- SQLAlchemy model and Pydantic schemas implemented.
- CRUD APIs implemented.
- Rating and review-status validation implemented.
- Duplicate appointment review handling implemented.
- Database migration generated and applied.
- Automated tests completed.

## Test Results

- Total automated tests: **95 passed**
