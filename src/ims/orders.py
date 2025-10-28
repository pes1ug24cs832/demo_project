"""Orders management module for the IMS application."""
from typing import List, Optional, Dict
from . import Order, OrderItem, Product
from .database import get_db
from .products import adjust_stock

class OrderError(Exception):
    """Base class for order-related errors."""
    pass

def create_order(
    type: str,
    supplier_id: int,
    items: List[Dict[str, float]]  # List of {product_id, quantity, price}
) -> Order:
    """Create a new order."""
    if type not in ["purchase", "sale"]:
        raise OrderError("Order type must be 'purchase' or 'sale'")

    with get_db() as db:
        # Calculate total amount
        total_amount = sum(item["price"] * item["quantity"] for item in items)
        
        # Create order
        order = Order(
            type=type,
            supplier_id=supplier_id,
            status="pending",
            total_amount=total_amount
        )
        db.add(order)
        db.flush()  # Get order ID
        
        # Create order items
        for item in items:
            order_item = OrderItem(
                order_id=order.id,
                product_id=item["product_id"],
                quantity=item["quantity"],
                price=item["price"]
            )
            db.add(order_item)
        
        return order

def get_order(order_id: int) -> Optional[Order]:
    """Get an order by ID."""
    with get_db() as db:
        return db.query(Order).filter(Order.id == order_id).first()

def list_orders(type: Optional[str] = None) -> List[Order]:
    """List all orders, optionally filtered by type."""
    with get_db() as db:
        query = db.query(Order)
        if type:
            query = query.filter(Order.type == type)
        return query.all()

def complete_order(order_id: int) -> Order:
    """Complete an order and update inventory."""
    with get_db() as db:
        order = db.query(Order).filter(Order.id == order_id).first()
        if not order:
            raise OrderError(f"Order with ID {order_id} not found")
        
        if order.status != "pending":
            raise OrderError(f"Order {order_id} is already {order.status}")
        
        # Update inventory based on order type
        for item in order.items:
            quantity_change = item.quantity if order.type == "purchase" else -item.quantity
            adjust_stock(item.product_id, quantity_change)
        
        order.status = "completed"
        return order

def cancel_order(order_id: int) -> Order:
    """Cancel an order."""
    with get_db() as db:
        order = db.query(Order).filter(Order.id == order_id).first()
        if not order:
            raise OrderError(f"Order with ID {order_id} not found")
        
        if order.status != "pending":
            raise OrderError(f"Order {order_id} is already {order.status}")
        
        order.status = "cancelled"
        return order