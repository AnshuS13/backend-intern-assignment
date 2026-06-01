# Backend Developer Internship Assignment

## Overview

This project is a scalable REST API built using FastAPI with authentication and CRUD functionality.

Features:

* User Registration
* User Login
* Password Hashing
* JWT Authentication
* Role-Based User Model
* Notes CRUD Operations
* SQLite Database Integration
* Swagger API Documentation
* Basic Frontend UI using HTML, CSS and JavaScript

---

## Tech Stack

Backend:

* FastAPI
* SQLAlchemy
* SQLite
* Python-JOSE (JWT)

Frontend:

* HTML
* CSS
* JavaScript

---

## Setup Instructions

### Clone Repository

```bash
git clone <repository-url>
cd backend_intern_assignment
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Backend

```bash
uvicorn main:app --reload
```

Backend URL:

```
http://127.0.0.1:8000
```

Swagger Documentation:

```
http://127.0.0.1:8000/docs
```

### Run Frontend

Open:

```
index.html
```

Or use Live Server extension in VS Code.

---

## API Endpoints

### Authentication

POST /register

POST /login

### Notes

GET /notes

POST /notes

PUT /notes/{note_id}

DELETE /notes/{note_id}

---

## Database

SQLite database stored in:

```
app.db
```

---

## Scalability Considerations

Future improvements:

* PostgreSQL deployment
* Redis caching
* Docker containerization
* Microservice architecture
* Role-based authorization middleware
* Token expiration and refresh tokens

---

## Author

Anshu Singh
Backend Developer Internship Assignment
