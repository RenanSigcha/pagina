from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class CoSigner(Base):
    __tablename__ = "co_signers"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    customer_id: Mapped[int] = mapped_column(ForeignKey("customers.id"), unique=True, nullable=False)
    first_names: Mapped[str] = mapped_column(String(150), nullable=False)
    last_names: Mapped[str] = mapped_column(String(150), nullable=False)
    national_id: Mapped[str] = mapped_column(String(50), nullable=False)
    phone: Mapped[str | None] = mapped_column(String(50))

    customer = relationship("Customer", back_populates="co_signer")
