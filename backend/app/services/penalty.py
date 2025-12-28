from __future__ import annotations

from datetime import date


def calculate_days_overdue(due_date: date, as_of: date) -> int:
    return max((as_of - due_date).days, 0)


def calculate_penalty(amount_due: float, days_overdue: int) -> float:
    if days_overdue < 6:
        return 0
    if 6 <= days_overdue <= 30:
        return round(amount_due * 0.0033 * days_overdue, 2)
    if 31 <= days_overdue <= 180:
        daily = amount_due * 0.00067 * (days_overdue - 30)
        fixed = amount_due * 0.10
        return round(fixed + daily, 2)
    fixed = amount_due * 0.22
    return round(fixed, 2)
