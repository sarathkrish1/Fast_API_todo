# FastAPI Todo App with Authentication

## Project Overview

This project is a RESTful Todo Management API built using FastAPI. It allows users to register, log in, and perform CRUD (Create, Read, Update, Delete) operations on todo tasks. The project follows a layered architecture using APIRouter, Pydantic models, service classes, and in-memory storage without a database.

---

## Features

* User Registration
* User Login
* Create Todo
* View All Todos
* View Todo by ID
* Update Todo
* Delete Todo
* Input Validation using Pydantic
* Automatic API Documentation using Swagger UI
* Layered Project Architecture

---

## Tech Stack

* Python
* FastAPI
* Pydantic
* Uvicorn
* Swagger UI

---

## Project Structure

```text
TODO_FASTAPI/
│
├── api/
│   ├── auth.py
│   └── todo.py
│
├── core/
│   ├── __init__.py
│   ├── config.py
│   └── exceptions.py
│
├── models/
│   ├── user.py
│   └── todo.py
│
├── services/
│   ├── auth_service.py
│   └── todo_service.py
│
├── storage/
│   └── data.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

### Clone the Repository

```bash
git clone <repository-url>
cd TODO_FASTAPI
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / Mac

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Application

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

Server will run at:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

---

## API Endpoints

### Authentication

| Method | Endpoint       | Description         |
| ------ | -------------- | ------------------- |
| POST   | /auth/register | Register a new user |
| POST   | /auth/login    | Login user          |

### Todo Operations

| Method | Endpoint         | Description       |
| ------ | ---------------- | ----------------- |
| POST   | /todos           | Create a new todo |
| GET    | /todos           | Get all todos     |
| GET    | /todos/{todo_id} | Get todo by ID    |
| PUT    | /todos/{todo_id} | Update todo       |
| DELETE | /todos/{todo_id} | Delete todo       |

---

## Sample Request

### Register User

```json
{
  "username": "sarath",
  "password": "sarath123"
}
```

### Create Todo

```json
{
  "id": 1,
  "title": "Learn FastAPI",
  "completed": false
}
```

---

## Architecture

```text
User
 ↓
Swagger UI
 ↓
API Layer
(auth.py / todo.py)
 ↓
Service Layer
(auth_service.py / todo_service.py)
 ↓
Storage Layer
(data.py)
 ↓
Response
```

---

## Future Enhancements

* JWT Authentication
* Database Integration (MySQL/PostgreSQL)
* Password Hashing
* User-specific Todos
* Docker Deployment
* Unit Testing

---

## Author

Sarath Krishnan

B.Tech Computer Science and Engineering (AIML)

SRM Institute of Science and Technology
