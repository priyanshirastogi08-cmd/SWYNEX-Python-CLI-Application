from collections import defaultdict
from typing import Any
class ExpenseTracker:
    def __init__(self, expenses: list[dict[str, Any]] | None = None) -> None:
        self.expenses: list[dict[str, Any]] = expenses if expenses is not None else []
    def add_expense(self, amount: float, category: str, date: str, note: str = "") -> dict[str, Any]:
        next_id = max((item.get("id", 0) for item in self.expenses), default=0) + 1
        record = {
            "id": next_id,
            "amount": amount,
            "category": category.title(),
            "date": date,
            "note": note,
        }
        self.expenses.append(record)
        return record
    def list_expenses(self, category: str | None = None) -> list[dict[str, Any]]:
        if not category:
            return list(self.expenses)
        target = category.strip().lower()
        return [item for item in self.expenses if item["category"].lower() == target]
    def summary_by_category(self) -> dict[str, float]:
        totals: dict[str, float] = defaultdict(float)
        for item in self.expenses:
            totals[item["category"]] += float(item["amount"])
        return dict(totals)
    def total_spent(self) -> float:
        return round(sum(float(item["amount"]) for item in self.expenses), 2)