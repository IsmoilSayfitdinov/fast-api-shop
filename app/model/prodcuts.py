from .base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, func
from datetime import datetime
from decimal import Decimal

class Products(Base):
    __tablename__ = "products"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str | None] = mapped_column(nullable=False, index=True)
    description: Mapped[str]
    price: Mapped[Decimal] = mapped_column(nullable=False)
    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"))
    image_url: Mapped[str]
    created_at: Mapped[datetime] = mapped_column(default=func.now())
    
    category = relationship("Category", back_populates="products")
    
    def __repr__(self):
        return f"<Product(id={self.id} 'name={self.name}', price={self.price} )"