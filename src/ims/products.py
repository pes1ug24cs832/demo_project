"""Products management module for the IMS application."""
from typing import List, Optional
from sqlalchemy import or_
from . import Product
from .database import get_db

class ProductError(Exception):
    """Base class for product-related errors."""
    pass

def create_product(
    name: str,
    sku: str,
    price: float,
    description: Optional[str] = None,
    quantity: int = 0
) -> Product:
    """Create a new product."""
    with get_db() as db:
        if db.query(Product).filter(Product.sku == sku).first():
            raise ProductError(f"Product with SKU {sku} already exists")
        
        product = Product(
            name=name,
            sku=sku,
            price=price,
            description=description,
            quantity=quantity
        )
        db.add(product)
        return product

def get_product(product_id: int) -> Optional[Product]:
    """Get a product by ID."""
    with get_db() as db:
        return db.query(Product).filter(Product.id == product_id).first()

def get_product_by_sku(sku: str) -> Optional[Product]:
    """Get a product by SKU."""
    with get_db() as db:
        return db.query(Product).filter(Product.sku == sku).first()

def list_products() -> List[Product]:
    """List all products."""
    with get_db() as db:
        return db.query(Product).all()

def search_products(query: str) -> List[Product]:
    """Search products by name or SKU."""
    with get_db() as db:
        return db.query(Product).filter(
            or_(
                Product.name.ilike(f"%{query}%"),
                Product.sku.ilike(f"%{query}%")
            )
        ).all()

def update_product(
    product_id: int,
    name: Optional[str] = None,
    price: Optional[float] = None,
    description: Optional[str] = None,
    quantity: Optional[int] = None
) -> Product:
    """Update a product's details."""
    with get_db() as db:
        product = db.query(Product).filter(Product.id == product_id).first()
        if not product:
            raise ProductError(f"Product with ID {product_id} not found")
        
        if name:
            product.name = name
        if price is not None:
            product.price = price
        if description is not None:
            product.description = description
        if quantity is not None:
            product.quantity = quantity
        
        return product

def delete_product(product_id: int) -> None:
    """Delete a product."""
    with get_db() as db:
        product = db.query(Product).filter(Product.id == product_id).first()
        if not product:
            raise ProductError(f"Product with ID {product_id} not found")
        
        db.delete(product)

def adjust_stock(product_id: int, quantity_change: int) -> Product:
    """Adjust product stock quantity."""
    with get_db() as db:
        product = db.query(Product).filter(Product.id == product_id).first()
        if not product:
            raise ProductError(f"Product with ID {product_id} not found")
        
        new_quantity = product.quantity + quantity_change
        if new_quantity < 0:
            raise ProductError("Insufficient stock")
        
        product.quantity = new_quantity
        return product