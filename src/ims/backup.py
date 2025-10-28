"""Backup and restore functionality for the IMS application."""
import os
import shutil
import json
from datetime import datetime
from typing import List

from . import Product, Supplier, Order
from .database import get_db, DB_PATH


BACKUP_DIR = "backups"


def create_backup() -> str:
    """Create a backup of the current database state."""
    # Ensure backup directory exists
    os.makedirs(BACKUP_DIR, exist_ok=True)

    # Create backup filename with timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_path = os.path.join(BACKUP_DIR, f"backup_{timestamp}")

    # Create data directory
    os.makedirs(f"{backup_path}_data", exist_ok=True)

    with get_db() as db:
        # Backup products
        products = db.query(Product).all()
        products_data = [
            {
                "id": p.id,
                "name": p.name,
                "sku": p.sku,
                "description": p.description,
                "price": p.price,
                "quantity": p.quantity
            }
            for p in products
        ]

        # Backup suppliers
        suppliers = db.query(Supplier).all()
        suppliers_data = [
            {
                "id": s.id,
                "name": s.name,
                "contact_name": s.contact_name,
                "email": s.email,
                "phone": s.phone,
                "address": s.address
            }
            for s in suppliers
        ]

        # Backup orders
        orders = db.query(Order).all()
        orders_data = []
        for order in orders:
            order_items = [
                {
                    "product_id": item.product_id,
                    "quantity": item.quantity,
                    "price": item.price
                }
                for item in order.items
            ]
            orders_data.append({
                "id": order.id,
                "type": order.type,
                "supplier_id": order.supplier_id,
                "status": order.status,
                "total_amount": order.total_amount,
                "items": order_items
            })

    # Save data to JSON files
    with open(f"{backup_path}_data/products.json", "w") as f:
        json.dump(products_data, f, indent=2)

    with open(f"{backup_path}_data/suppliers.json", "w") as f:
        json.dump(suppliers_data, f, indent=2)

    with open(f"{backup_path}_data/orders.json", "w") as f:
        json.dump(orders_data, f, indent=2)

    # Copy database file
    shutil.copy2(DB_PATH, f"{backup_path}.db")

    return backup_path


def restore_backup(backup_path: str) -> None:
    """Restore the system from a backup."""
    if not os.path.exists(f"{backup_path}.db"):
        raise ValueError(f"Backup file not found: {backup_path}.db")

    # Stop the application (in production, this would need proper shutdown handling)

    # Restore database file
    shutil.copy2(f"{backup_path}.db", DB_PATH)

    # Load data from JSON files (if needed for verification)
    with open(f"{backup_path}_data/products.json", "r") as f:
        products_data = json.load(f)

    with open(f"{backup_path}_data/suppliers.json", "r") as f:
        suppliers_data = json.load(f)

    with open(f"{backup_path}_data/orders.json", "r") as f:
        orders_data = json.load(f)

    # Verify data integrity
    with get_db() as db:
        products_count = db.query(Product).count()
        suppliers_count = db.query(Supplier).count()
        orders_count = db.query(Order).count()

        if (products_count != len(products_data) or
                suppliers_count != len(suppliers_data) or
                orders_count != len(orders_data)):
            raise ValueError("Data integrity check failed")


def list_backups() -> List[str]:
    """List all available backups."""
    if not os.path.exists(BACKUP_DIR):
        return []

    backups = []
    for file in os.listdir(BACKUP_DIR):
        if file.endswith(".db"):
            backups.append(os.path.splitext(file)[0])

    return sorted(backups)
import os
import shutil
import json
from datetime import datetime
from typing import Dict, Any, List

from . import Product, Supplier, Order, OrderItem
from .database import get_db, DB_PATH

BACKUP_DIR = "backups"

def create_backup() -> str:
    """Create a backup of the current database state."""
    # Ensure backup directory exists
    os.makedirs(BACKUP_DIR, exist_ok=True)
    
    # Create backup filename with timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_path = os.path.join(BACKUP_DIR, f"backup_{timestamp}")
    
    # Create data directory
    os.makedirs(f"{backup_path}_data", exist_ok=True)
    
    with get_db() as db:
        # Backup products
        products = db.query(Product).all()
        products_data = [
            {
                "id": p.id,
                "name": p.name,
                "sku": p.sku,
                "description": p.description,
                "price": p.price,
                "quantity": p.quantity
            }
            for p in products
        ]
        
        # Backup suppliers
        suppliers = db.query(Supplier).all()
        suppliers_data = [
            {
                "id": s.id,
                "name": s.name,
                "contact_name": s.contact_name,
                "email": s.email,
                "phone": s.phone,
                "address": s.address
            }
            for s in suppliers
        ]
        
        # Backup orders
        orders = db.query(Order).all()
        orders_data = []
        for order in orders:
            order_items = [
                {
                    "product_id": item.product_id,
                    "quantity": item.quantity,
                    "price": item.price
                }
                for item in order.items
            ]
            orders_data.append({
                "id": order.id,
                "type": order.type,
                "supplier_id": order.supplier_id,
                "status": order.status,
                "total_amount": order.total_amount,
                "items": order_items
            })
    
    # Save data to JSON files
    with open(f"{backup_path}_data/products.json", "w") as f:
        json.dump(products_data, f, indent=2)
    
    with open(f"{backup_path}_data/suppliers.json", "w") as f:
        json.dump(suppliers_data, f, indent=2)
    
    with open(f"{backup_path}_data/orders.json", "w") as f:
        json.dump(orders_data, f, indent=2)
    
    # Copy database file
    shutil.copy2(DB_PATH, f"{backup_path}.db")
    
    return backup_path

def restore_backup(backup_path: str) -> None:
    """Restore the system from a backup."""
    if not os.path.exists(f"{backup_path}.db"):
        raise ValueError(f"Backup file not found: {backup_path}.db")
    
    # Stop the application (in production, this would need proper shutdown handling)
    
    # Restore database file
    shutil.copy2(f"{backup_path}.db", DB_PATH)
    
    # Load data from JSON files (if needed for verification)
    with open(f"{backup_path}_data/products.json", "r") as f:
        products_data = json.load(f)
    
    with open(f"{backup_path}_data/suppliers.json", "r") as f:
        suppliers_data = json.load(f)
    
    with open(f"{backup_path}_data/orders.json", "r") as f:
        orders_data = json.load(f)
    
    # Verify data integrity
    with get_db() as db:
        products_count = db.query(Product).count()
        suppliers_count = db.query(Supplier).count()
        orders_count = db.query(Order).count()
        
        if (products_count != len(products_data) or
            suppliers_count != len(suppliers_data) or
            orders_count != len(orders_data)):
            raise ValueError("Data integrity check failed")

def list_backups() -> List[str]:
    """List all available backups."""
    if not os.path.exists(BACKUP_DIR):
        return []
    
    backups = []
    for file in os.listdir(BACKUP_DIR):
        if file.endswith(".db"):
            backups.append(os.path.splitext(file)[0])
    
    return sorted(backups)