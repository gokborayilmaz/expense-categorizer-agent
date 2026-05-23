from typing import List, Optional
from pydantic import BaseModel, Field

class Expense(BaseModel):
    date: str = Field(description="The date of the transaction")
    description: str = Field(description="Raw description or merchant name")
    amount: float = Field(description="The transaction amount in numeric form")
    category: str = Field(description="The most appropriate category e.g., Groceries, Transport, Entertainment, Utilities, Dining, etc.")

class CategoryTotal(BaseModel):
    category: str = Field(description="The category name (e.g., Groceries, Transport)")
    total_amount: float = Field(description="The total sum of all expenses in this category")

class CategorizedExpenses(BaseModel):
    expenses: List[Expense] = Field(description="List of categorized expenses")
    category_totals: List[CategoryTotal] = Field(description="List of totals for each category")
    summary: str = Field(description="A brief summary of the expenses provided in the list")
