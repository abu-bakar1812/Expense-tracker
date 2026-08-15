from fastapi import FastAPI, Depends

from routers import auth, expenses
from dependcies import get_current_user


app = FastAPI(
    title="Expense Tracker API",
    description="Simple Expense Tracker Backend",
    version="1.0.0"
)


# ==========================================
# ROUTERS
# ==========================================

# Authentication routes
app.include_router(auth.router)

# Expense routes
app.include_router(expenses.router)


# ==========================================
# HOME
# ==========================================

@app.get("/")
def home():
    return {
        "message": "Expense Tracker API is running!"
    }


# ==========================================
# PROTECTED PROFILE
# ==========================================

@app.get("/profile")
def profile(
    current_user: dict = Depends(get_current_user)
):
    return {
        "message": "You are authenticated!",
        "name": current_user["name"],
        "email": current_user["email"]
    }