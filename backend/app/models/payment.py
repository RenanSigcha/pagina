from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Payment(Base):
    __tablename__ = "payments"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    credit_id: Mapped[int] = mapped_column(ForeignKey("credits.id"), nullable=False)
    installment_id: Mapped[int | None] = mapped_column(ForeignKey("credit_installments.id"))
    collector_user_id: Mapped[int | None] = mapped_column(ForeignKey("users.id"))
    amount: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)
    penalty_applied: Mapped[float] = mapped_column(Numeric(12, 2), default=0)
    principal_applied: Mapped[float] = mapped_column(Numeric(12, 2), default=0)
    payment_method: Mapped[str | None] = mapped_column(String(50))
    paid_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    credit = relationship("Credit", back_populates="payments")
    installment = relationship("CreditInstallment", back_populates="payments")
    collector = relationship("User", back_populates="payments")
