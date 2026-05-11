from sqlalchemy.orm import relationship, Mapped, mapped_column
from .base import Base

class Category(Base):
    __tablename__ = "categories"
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(unique=True, nullable=False, index=True)
    slug: Mapped[str] = mapped_column(unique=True, nullable=False, index=True)
    
    products = relationship("Products", back_populates="category")