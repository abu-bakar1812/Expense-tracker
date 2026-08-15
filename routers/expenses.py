from fastapi import APIRouter, Depends, HTTPException
from bson import ObjectId
from datetime import datetime

from schemas import ExpenseCreate, ExpenseUpdate
from dependcies import get_current_user
from database import expenses_collection


router = APIRouter(
    prefix="/expenses",
    tags=["Expenses"]
)


# ==================================================
# CREATE EXPENSE
# ==================================================

@router.post("/")
def create_expense(
    expense: ExpenseCreate,
    current_user: dict = Depends(get_current_user)
):

    new_expense = {
        "user_id": current_user["_id"],
        "title": expense.title,
        "amount": expense.amount,
        "category": expense.category,
        "description": expense.description,
        "created_at": datetime.utcnow()
    }

    result = expenses_collection.insert_one(
        new_expense
    )

    return {
        "message": "Expense created successfully",
        "expense_id": str(result.inserted_id)
    }


# ==================================================
# GET ALL MY EXPENSES
# ==================================================

@router.get("/")
def get_my_expenses(
    current_user: dict = Depends(get_current_user)
):

    expenses = list(
        expenses_collection.find({
            "user_id": current_user["_id"]
        })
    )

    result = []

    for expense in expenses:

        result.append({
            "id": str(expense["_id"]),
            "title": expense["title"],
            "amount": expense["amount"],
            "category": expense["category"],
            "description": expense["description"],
            "created_at": expense.get("created_at")
        })

    return {
        "total": len(result),
        "expenses": result
    }


# ==================================================
# EXPENSE SUMMARY
# ==================================================

@router.get("/summary")
def expense_summary(
    current_user: dict = Depends(get_current_user)
):

    expenses = list(
        expenses_collection.find({
            "user_id": current_user["_id"]
        })
    )

    total_expenses = 0
    total_amount = 0

    category_summary = {}

    for expense in expenses:

        amount = expense["amount"]
        category = expense["category"]

        total_expenses += 1
        total_amount += amount

        if category not in category_summary:
            category_summary[category] = 0

        category_summary[category] += amount

    return {
        "total_expenses": total_expenses,
        "total_amount": total_amount,
        "category_summary": category_summary
    }


# ==================================================
# GET SINGLE EXPENSE
# ==================================================

@router.get("/{expense_id}")
def get_single_expense(
    expense_id: str,
    current_user: dict = Depends(get_current_user)
):

    try:

        object_id = ObjectId(expense_id)

    except Exception:

        raise HTTPException(
            status_code=400,
            detail="Invalid expense ID"
        )

    expense = expenses_collection.find_one({
        "_id": object_id,
        "user_id": current_user["_id"]
    })

    if not expense:

        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return {
        "id": str(expense["_id"]),
        "title": expense["title"],
        "amount": expense["amount"],
        "category": expense["category"],
        "description": expense["description"],
        "created_at": expense.get("created_at")
    }


# ==================================================
# UPDATE EXPENSE
# ==================================================

@router.put("/{expense_id}")
def update_expense(
    expense_id: str,
    expense: ExpenseUpdate,
    current_user: dict = Depends(get_current_user)
):

    try:

        object_id = ObjectId(expense_id)

    except Exception:

        raise HTTPException(
            status_code=400,
            detail="Invalid expense ID"
        )

    update_data = expense.model_dump(
        exclude_unset=True
    )

    if not update_data:

        raise HTTPException(
            status_code=400,
            detail="No data provided for update"
        )

    update_data["updated_at"] = datetime.utcnow()

    result = expenses_collection.update_one(
        {
            "_id": object_id,
            "user_id": current_user["_id"]
        },
        {
            "$set": update_data
        }
    )

    if result.matched_count == 0:

        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return {
        "message": "Expense updated successfully"
    }


# ==================================================
# DELETE EXPENSE
# ==================================================

@router.delete("/{expense_id}")
def delete_expense(
    expense_id: str,
    current_user: dict = Depends(get_current_user)
):

    try:

        object_id = ObjectId(expense_id)

    except Exception:

        raise HTTPException(
            status_code=400,
            detail="Invalid expense ID"
        )

    result = expenses_collection.delete_one({
        "_id": object_id,
        "user_id": current_user["_id"]
    })

    if result.deleted_count == 0:

        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return {
        "message": "Expense deleted successfully"
    }
# ==================================================
# FILTER EXPENSES BY CATEGORY
# ==================================================

@router.get("/filter")
def filter_expenses(
    category: str,
    current_user: dict = Depends(get_current_user)
):

    expenses = list(
        expenses_collection.find({
            "user_id": current_user["_id"],
            "category": category
        })
    )

    result = []

    for expense in expenses:

        result.append({
            "id": str(expense["_id"]),
            "title": expense["title"],
            "amount": expense["amount"],
            "category": expense["category"],
            "description": expense["description"],
            "created_at": expense.get("created_at")
        })

    return {
        "category": category,
        "total": len(result),
        "expenses": result
    }