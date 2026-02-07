# Flask Distributed Task Processing System

This project is a distributed task processing system built with Flask, Redis, and PostgreSQL. It allows users to register, login, and submit tasks (jobs) that are processed asynchronously by background workers. The system also includes an admin role for monitoring a Dead Letter Queue (DLQ) for failed jobs.

## Features

*   User registration and authentication using JWT (JSON Web Tokens).
*   Role-based access control (RBAC) with "user" and "admin" roles.
*   Asynchronous task processing using Redis Streams.
*   Background worker to process tasks.
*   Dead Letter Queue (DLQ) for failed jobs, accessible by admins.
*   Database integration with PostgreSQL using Flask-SQLAlchemy.
*   Database migrations with Flask-Migrate and Alembic.

## Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd Flask_Distributed_Task_Processing_System
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up the environment variables:**
    Create a `.env` file in the project root and add the following:
    ```
    SECRET_KEY='your-secret-key'
    SQLALCHEMY_DATABASE_URI='postgresql://user:password@localhost/dbname'
    JWT_SECRET_KEY='your-jwt-secret-key'
    ```

5.  **Set up the database:**
    Ensure you have PostgreSQL running and the database specified in `SQLALCHEMY_DATABASE_URI` exists. Then, initialize the database:
    ```bash
    flask db init
    flask db migrate -m "Initial migration."
    flask db upgrade
    ```

## Running the Application

To start the Flask web server, run:
```bash
python run.py
```
The application will be available at `http://127.0.0.1:5000`.

## Running the Worker

To start the background worker for processing tasks, run:
```bash
python worker/worker.py
```

## API Documentation

### Authentication

#### `POST auth/register`

Register a new user.

**Request Body:**
```json
{
    "username": "testuser",
    "password": "password123",
    "role": "user"
}
```

**Response (201):**
```json
{
    "message": "User registered successfully."
}
```

#### `POST auth/login`

Login to get a JWT access token.

**Request Body:**
```json
{
    "username": "testuser",
    "password": "password123"
}
```

**Response (200):**
```json
{
    "access_token": "your.jwt.token"
}
```

### Jobs

#### `POST api/jobs`

Submit a new job. Requires a valid JWT token.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Request Body:**
```json
{
    "task": "Process data for user"
}
```

**Response (201):**
```json
{
    "job_id": "some-unique-job-id"
}
```

#### `GET api/jobs`

List jobs. Requires a valid JWT token.
*   Users can only see their own jobs.
*   Admins can see all jobs.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response (200):**
```json
[
    {
        "job_id": "some-unique-job-id",
        "task": "Process data for user",
        "status": "completed",
        "retries": 0
    }
]
```

### Admin

#### `GET api/admin/dlq`

View the Dead Letter Queue. Requires a valid JWT token with an "admin" role.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response (200):**
An array of failed job entries from the Redis stream.

## Project Structure

```
.
├── app/
│   ├── __init__.py
│   ├── auth.py
│   ├── config.py
│   ├── decorators.py
│   ├── job_service.py
│   ├── models.py
│   ├── redis_client.py
│   └── routes.py
├── worker/
│   └── worker.py
├── .env
├── .gitignore
├── requirements.txt
└── run.py
```
