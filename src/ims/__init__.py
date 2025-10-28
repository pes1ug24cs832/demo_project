"""Models for the IMS application."""
from datetime import datetime
import enum
from sqlalchemy import (
    Column, Integer, String, Float, DateTime, ForeignKey, Enum
)
from sqlalchemy.orm import relationship

from .database import Base


class UserRole(enum.Enum):
    """User roles in the system."""
    ADMIN = "admin"
    USER = "user"


class User(Base):
    """User model for authentication."""
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    username = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)
    role = Column(Enum(UserRole), nullable=False, default=UserRole.USER)
    created_at = Column(DateTime, default=datetime.utcnow)


class Product(Base):
    """Product model for inventory items."""
    __tablename__ = "products"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    description = Column(String)
    sku = Column(String, unique=True, nullable=False)
    price = Column(Float, nullable=False)
    quantity = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )


class Supplier(Base):
    """Supplier model for product vendors."""
    __tablename__ = "suppliers"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    contact_name = Column(String)
    email = Column(String)
    phone = Column(String)
    address = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)


class Order(Base):
    """Order model for purchase and sales transactions."""
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True)
    type = Column(String, nullable=False)  # "purchase" or "sale"
    supplier_id = Column(Integer, ForeignKey("suppliers.id"))
    status = Column(String, nullable=False)  # "pending", "completed", "cancelled"
    total_amount = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    supplier = relationship("Supplier")
    items = relationship("OrderItem", back_populates="order")


class OrderItem(Base):
    """OrderItem model for items in an order."""
    __tablename__ = "order_items"

    id = Column(Integer, primary_key=True)
    order_id = Column(Integer, ForeignKey("orders.id"))
    product_id = Column(Integer, ForeignKey("products.id"))
    quantity = Column(Integer, nullable=False)
    price = Column(Float, nullable=False)

    order = relationship("Order", back_populates="items")
    product = relationship("Product")