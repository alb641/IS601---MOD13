# IS601 Module 13 — FastAPI JWT Registration and Login

## Project Overview

Module 13 extends the FastAPI Calculator application by adding user registration and login functionality with JWT authentication. The application uses PostgreSQL to store user information and securely hashed passwords. Users can register through a browser interface, log in, and receive a JWT access token.

This module builds on the existing database and authentication functionality from Module 12 by adding browser-based registration and login pages, client-side validation, and automated end-to-end testing.

## Technologies Used

- Python 3.13 and FastAPI
- PostgreSQL and SQLAlchemy
- Pydantic
- JWT authentication
- Password hashing with bcrypt
- HTML and JavaScript
- Docker and Docker Compose
- pytest and Playwright
- GitHub Actions CI/CD
- Trivy security scanning

## Application Features

### User Registration

Users can access the registration page at '/register'.

The registration form collects:
- First name
- Last name
- Email
- Username
- Password

Client-side validation checks that passwords contain at least six characters, an uppercase letter, a lowercase letter, and a number. The backend also validates registration data and securely hashes passwords before storing them in PostgreSQL.

The registration API endpoint is 'POST /users/register'.

### User Login

Users can access the login page at '/login'.

Users can log in using their username or email and password. Successful authentication returns a JWT access token, which the browser stores in local storage.

The login API endpoint is 'POST /users/login'.

Incorrect login credentials return an HTTP 401 response.

### Existing Calculator Functionality

The application retains its existing calculator functionality and calculation BREAD operations:

- Add
- Browse
- Read
- Edit
- Delete

### PostgreSQL Persistence

SQLAlchemy models manage user and calculation records, while PostgreSQL stores application data. Passwords are hashed rather than stored as plain text.

## Installation and Setup

### 1. Clone the Repository

git clone https://github.com/alb641/IS601-MOD13.git
cd IS601-MOD13


### 2. Create a Virtual Environment

On Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Configure `DATABASE_URL`, `TEST_DATABASE_URL`, and `SECRET_KEY` for your local environment. Keep `.env` and all secret values out of version control.

### 5. Start PostgreSQL

```powershell
docker compose up -d db
```

### 6. Start FastAPI

```powershell
python -m uvicorn main:app --reload
```

**Application:** http://127.0.0.1:8000

**Registration:** http://127.0.0.1:8000/register

**Login:** http://127.0.0.1:8000/login

**Swagger API Documentation:** http://127.0.0.1:8000/docs

## Automated Testing

The project uses pytest and Playwright for automated testing.

End-to-end tests cover:
- Existing calculator functionality
- Successful user registration
- Incorrect login credentials
- Successful login and JWT token storage
- Client-side rejection of short passwords

Run the complete test suite:

```powershell
python -m pytest -q
```

**Latest confirmed local result: 96 passed, 1 skipped, 0 failed.**

## Docker and CI/CD

Docker and Docker Compose provide a containerized application and PostgreSQL environment.

GitHub Actions automates dependency installation, testing, security scanning with Trivy, and Docker image publishing to Docker Hub when the workflow succeeds.

**Docker Hub:** https://hub.docker.com/r/aliyahb4/is601-mod13

## Repository

**GitHub:** https://github.com/alb641/IS601-MOD13
