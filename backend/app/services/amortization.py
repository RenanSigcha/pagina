from datetime import date

from app.models.credit_installment import CreditInstallment


def _add_months(source: date, months: int) -> date:
    month = source.month - 1 + months
    year = source.year + month // 12
    month = month % 12 + 1
    day = min(source.day, _last_day_of_month(year, month))
    return date(year, month, day)


def _last_day_of_month(year: int, month: int) -> int:
    if month == 12:
        return 31
    next_month = date(year, month + 1, 1)
    return (next_month - date.resolution).day


def generate_installments(total_amount: float, term_months: int, start_date: date) -> list[CreditInstallment]:
    amount = round(total_amount / term_months, 2)
    total_assigned = round(amount * term_months, 2)
    adjustment = round(total_amount - total_assigned, 2)
    installments: list[CreditInstallment] = []
    for i in range(1, term_months + 1):
        due_date = _add_months(start_date, i)
        installment_amount = amount
        if i == term_months and adjustment != 0:
            installment_amount = round(amount + adjustment, 2)
        installments.append(
            CreditInstallment(
                installment_number=i,
                due_date=due_date,
                amount=installment_amount,
                paid_amount=0,
                status="pending",
            )
        )
    return installments
