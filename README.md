## HRMS Lite – Full Stack Application

### Project Overview

HRMS Lite is a lightweight Human Resource Management System designed to manage employee records and track daily attendance. The application provides an admin interface to add, view, delete, and restore employees, mark attendance, and view summarized insights such as total employees and attendance statistics. The system is built with a modular and scalable architecture on both frontend and backend, focusing on clean design, validation, and production-ready practices.

---

### Tech Stack Used

Frontend:

* React (Vite)
* React Router DOM
* Axios
* Tailwind CSS

Backend:

* FastAPI
* SQLAlchemy ORM
* Pydantic
* SQLite Database

Architecture:

* Layered backend (router, service, repository, model, schema)
* Modular frontend (features, common components, hooks)

---

### Steps to Run the Project Locally

Prerequisites:

* Node.js (v18 or above recommended)
* Python 3.10+
* uv package manager (or pip if preferred)

1. Clone the Repository

```
git clone <your-repo-url>
cd FullStack_code
```

2. Setup and Run Backend

```
cd fastapi-app

# Install dependencies using uv
uv add fastapi uvicorn sqlalchemy "pydantic[email]"

# Run the backend server
uv run uvicorn main:app --reload
```

Backend will be available at:

```
http://127.0.0.1:8000
```

API docs:

```
http://127.0.0.1:8000/docs
```

3. Setup and Run Frontend

```
cd ../react-app

# Install dependencies
npm install

# Run development server
npm run dev
```

Frontend will be available at:

```
http://localhost:5173
```

4. Environment Configuration
   Create a `.env` file inside `react-app` with:

```
VITE_API_URL=http://127.0.0.1:8000
```

Restart the frontend after updating the environment file.
