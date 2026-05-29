# FastAPI Customer Management System 🚀

A robust and modern REST API built with **FastAPI**, **SQLModel**, and **Alembic**. This project implements a complete management system for Customers, Plans, and Transactions, featuring global basic authentication and automated testing.

## 🌟 Features

-   **Full CRUD**: Manage Customers, Plans, and Transactions.
-   **Security**: Global HTTP Basic Authentication.
-   **Database**: SQLModel (SQLAlchemy + Pydantic) for elegant data modeling.
-   **Migrations**: Alembic for database version control.
-   **Validation**: Strict data validation using Pydantic schemas.
-   **Documentation**: Automatic Swagger (OpenAPI) and ReDoc documentation.
-   **Testing**: Automated test suite with Pytest and in-memory SQLite for speed.
-   **Timezone Support**: Utility endpoints to get current time by ISO country code.

## 🛠️ Tech Stack

-   **Language**: Python 3.10+
-   **Framework**: FastAPI
-   **ORM**: SQLModel
-   **Database**: SQLite (Development) / PostgreSQL (Production ready)
-   **Migrations**: Alembic
-   **Testing**: Pytest

## 🚀 Quick Start

### 1. Clone the repository
```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

### 2. Set up environment variables
Create a `.env` file based on the example:
```bash
cp .env.example .env
```
Edit your `.env` file with your credentials:
```env
ADMIN_USER=Edward
ADMIN_PASSWORD=Edward--117
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run migrations
```bash
alembic upgrade head
```

### 5. Start the application
```bash
fastapi dev app/main.py
```

Visit `http://127.0.0.1:8000/docs` to see the interactive API documentation.

## 🧪 Testing

The project uses `pytest` for automated testing. To run the tests:

```bash
pytest app/tests/ -v
```

## 📂 Project Structure

```text
├── alembic/              # Database migration scripts
├── app/
│   ├── routers/          # API Route definitions
│   └── tests/            # Automated test suite
├── db.py                 # Database configuration
├── models.py             # SQLModel data models
└── main.py               # Main application entry point
```

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---
Developed by **Edward** - [Your LinkedIn](https://www.linkedin.com/in/jesus-eduardo-castillo?utm_source=share_via&utm_content=profile&utm_medium=member_android)
