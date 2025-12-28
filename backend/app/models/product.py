from sqlalchemy import Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(150), nullable=False)
    sku: Mapped[str | None] = mapped_column(String(100), unique=True)
    category: Mapped[str] = mapped_column(String(50), nullable=False)
    contado_1: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)
    contado_2: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)
    reference_price: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)

    inventory_items = relationship("InventoryItem", back_populates="product")
    credit_items = relationship("CreditItem", back_populates="product")
