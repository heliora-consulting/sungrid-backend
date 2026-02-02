# SunGrid API Service

**Stack:** Python 3.11+, FastAPI, PostgreSQL, SQLAlchemy  
**Status:** MVP Development

## Overview

The `sungrid-backend` is the orchestration layer for the SunGrid.ai platform. It handles:
- User Authentication & RBAC (Role-Based Access Control).
- Project Data Persistence (PostgreSQL).
- Engineering Calculation Orchestration (via `sungrid-core`).

## Architecture

The project follows a **Service-Oriented Architecture** pattern:

```text
app/
├── api/            # Routes (Presentation Layer)
├── core/           # Configuration & Security
├── db/             # Database Connection
├── models/         # SQLAlchemy ORM Models (DB Tables)
├── schemas/        # Pydantic Models (Data Validation)
└── services/       # Business Logic (The bridge to sungrid-core)
```

## Prerequisites

- Python 3.11+
- PostgreSQL
- `sungrid-core` (must be installed in the environment)

## Setup & Installation

### 1. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
# Install the core logic library in editable mode
pip install -e ../sungrid-core
```

### 3. Configure Environment

Create a `.env` file in the root directory:

```ini
PROJECT_NAME="SunGrid API"
POSTGRES_SERVER=localhost
POSTGRES_USER=postgres
POSTGRES_PASSWORD=your_password
POSTGRES_DB=sungrid_db
SECRET_KEY=your_secret_key_here
```

### 4. Run Database Migrations

```bash
alembic upgrade head
```

## Running the Server

Start the development server with auto-reload:

```bash
uvicorn app.main:app --reload
```

- API Access: `http://localhost:8000`
- Documentation (Swagger UI): `http://localhost:8000/docs`