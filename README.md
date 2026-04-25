# FastAPI Login & Authentication Service

A modern, asynchronous RESTful API built with **FastAPI** for user registration and authentication. This service handles secure password hashing, user storage, and login verification.

## Features

- **Asynchronous Operations**: Fully async database interactions using `asyncio` and `aiosqlite`.
- **Database**: SQLite database with SQLAlchemy ORM.
- **Security**: Secure password hashing using `bcrypt`.
- **Validation**: Strict request/response validation using `Pydantic`.
- **Interactive Docs**: Auto-generated Swagger UI and ReDoc endpoints.

## Project Structure

```text
.
├── app/
│   ├── api/             # API Router definitions (/login, /signup)
│   ├── core/            # Core security operations (hashing/verifying passwords)
│   ├── crud/            # Database query functions (Create, Read, Update, Delete)
│   ├── db/              # Database configuration and session management
│   ├── schemas/         # Pydantic models for request & response validation
│   └── main.py          # FastAPI application initialization
├── requirements.txt     # Python dependencies
├── .gitignore           # Git ignore rules
└── users.db             # SQLite database file (generated automatically)
```

## Getting Started

### Prerequisites

- Python 3.8+
- `pip`

### Installation

1. **Clone the repository** (if applicable):
   ```bash
   git clone <repository-url>
   cd login
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv .venv
   ```

3. **Activate the virtual environment**:
   - **Windows**:
     ```bash
     .\.venv\Scripts\activate
     ```
   - **Mac/Linux**:
     ```bash
     source .venv/bin/activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

Start the FastAPI application using `uvicorn`:

```bash
uvicorn app.main:app --reload
```

The application will be available at: `http://127.0.0.1:8000`

## API Endpoints

Once the application is running, you can interact with the API or view the interactive documentation at `http://127.0.0.1:8000/docs`.

### 1. User Registration

- **URL**: `/signup`
- **Method**: `POST`
- **Description**: Registers a new user. The password is automatically hashed before being saved.
- **Request Body**:
  ```json
  {
    "username": "johndoe",
    "password": "securepassword123"
  }
  ```
- **Success Response** (200 OK):
  ```json
  {
    "id": 1,
    "username": "johndoe"
  }
  ```

### 2. User Login

- **URL**: `/login`
- **Method**: `POST`
- **Description**: Authenticates an existing user by verifying their credentials.
- **Request Body**:
  ```json
  {
    "username": "johndoe",
    "password": "securepassword123"
  }
  ```
- **Success Response** (200 OK):
  ```json
  {
    "message": "Login success",
    "user_name": "johndoe"
  }
  ```
- **Error Response** (404 Not Found):
  ```json
  {
    "detail": "The password for johndoe is incorrect"
  }
  ```

## Technologies Used

- [FastAPI](https://fastapi.tiangolo.com/) - Web framework
- [SQLAlchemy](https://www.sqlalchemy.org/) - Database ORM
- [Pydantic](https://docs.pydantic.dev/) - Data validation
- [bcrypt](https://github.com/pyca/bcrypt/) - Password hashing
- [Uvicorn](https://www.uvicorn.org/) - ASGI web server
