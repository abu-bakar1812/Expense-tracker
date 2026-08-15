# 💰 Expense Tracker API

A backend **Expense Tracker REST API** built with **FastAPI** and **MongoDB**.  
The application allows users to manage their personal expenses through a simple and structured API.

## 🚀 Features

- User registration
- User authentication
- Password hashing
- JWT-based authentication
- Create expenses
- View expenses
- Update expenses
- Delete expenses
- Expense categorization
- Expense amount and description management
- MongoDB database integration
- RESTful API architecture
- Swagger UI / OpenAPI documentation

## 🛠️ Technologies Used

- **Python**
- **FastAPI**
- **MongoDB Atlas**
- **PyMongo**
- **Pydantic**
- **JWT Authentication**
- **Password Hashing**
- **Uvicorn**
- **Swagger UI**
- **Git & GitHub**

## 📁 Project Structure

```text
expense-tracker/
│
├── main.py
├── database.py
├── schemas.py
├── dependcies.py
├── pyproject.toml
├── uv.lock
├── .gitignore
├── README.md
│
└── routers/
    ├── auth.py
    └── expenses.py