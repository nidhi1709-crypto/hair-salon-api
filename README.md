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
- Branch photos

### 2. Team Shifts & Leave
Manages staff shifts, attendance, and leave requests.

### 3. Reviews
Manages customer ratings, comments, and replies.

## Project Structure

```text
hair-salon-api/
│
├── app/
│   ├── api/
│   │   └── routes/
│   ├── database/
│   ├── models/
│   ├── schemas/
│   └── services/
│
├── migrations/
├── tests/
├── .env
├── .gitignore
├── alembic.ini
├── requirements.txt
└── README.md
```

## Setup Instructions

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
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

Create a `.env` file in the project root and configure your PostgreSQL connection:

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

After starting the server, open:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Running Tests

```bash
python -m pytest -v
```

## Current Progress

- Settings module database tables created.
- SQLAlchemy models implemented.
- Pydantic schemas implemented.
- Settings CRUD APIs implemented.
- Alembic migration generated and applied.
- Settings API tests completed successfully.

## Developer

Group 2 – Settings, Team Shifts & Leave, and Reviews