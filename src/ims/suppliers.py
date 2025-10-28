"""Suppliers management module for the IMS application."""
from typing import List, Optional
from . import Supplier
from .database import get_db

class SupplierError(Exception):
    """Base class for supplier-related errors."""
    pass

def create_supplier(
    name: str,
    contact_name: Optional[str] = None,
    email: Optional[str] = None,
    phone: Optional[str] = None,
    address: Optional[str] = None
) -> Supplier:
    """Create a new supplier."""
    with get_db() as db:
        supplier = Supplier(
            name=name,
            contact_name=contact_name,
            email=email,
            phone=phone,
            address=address
        )
        db.add(supplier)
        return supplier

def get_supplier(supplier_id: int) -> Optional[Supplier]:
    """Get a supplier by ID."""
    with get_db() as db:
        return db.query(Supplier).filter(Supplier.id == supplier_id).first()

def list_suppliers() -> List[Supplier]:
    """List all suppliers."""
    with get_db() as db:
        return db.query(Supplier).all()

def search_suppliers(query: str) -> List[Supplier]:
    """Search suppliers by name or contact name."""
    with get_db() as db:
        return db.query(Supplier).filter(
            Supplier.name.ilike(f"%{query}%") |
            Supplier.contact_name.ilike(f"%{query}%")
        ).all()

def update_supplier(
    supplier_id: int,
    name: Optional[str] = None,
    contact_name: Optional[str] = None,
    email: Optional[str] = None,
    phone: Optional[str] = None,
    address: Optional[str] = None
) -> Supplier:
    """Update a supplier's details."""
    with get_db() as db:
        supplier = db.query(Supplier).filter(Supplier.id == supplier_id).first()
        if not supplier:
            raise SupplierError(f"Supplier with ID {supplier_id} not found")
        
        if name:
            supplier.name = name
        if contact_name is not None:
            supplier.contact_name = contact_name
        if email is not None:
            supplier.email = email
        if phone is not None:
            supplier.phone = phone
        if address is not None:
            supplier.address = address
        
        return supplier

def delete_supplier(supplier_id: int) -> None:
    """Delete a supplier."""
    with get_db() as db:
        supplier = db.query(Supplier).filter(Supplier.id == supplier_id).first()
        if not supplier:
            raise SupplierError(f"Supplier with ID {supplier_id} not found")
        
        db.delete(supplier)