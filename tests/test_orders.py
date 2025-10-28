"""Test module for the orders functionality."""
import pytest
from ims import orders, products, suppliers
from ims.orders import OrderError

@pytest.fixture
def test_product():
    """Create a test product."""
    return products.create_product(
        name="Test Product",
        sku="TEST001",
        price=99.99,
        quantity=100
    )

@pytest.fixture
def test_supplier():
    """Create a test supplier."""
    return suppliers.create_supplier(
        name="Test Supplier",
        contact_name="John Doe"
    )

def test_create_order(test_product, test_supplier):
    """Test order creation."""
    # TC-ORD-01: Create purchase order
    items = [{
        "product_id": test_product.id,
        "quantity": 10,
        "price": 89.99
    }]
    
    order = orders.create_order(
        type="purchase",
        supplier_id=test_supplier.id,
        items=items
    )
    assert order.type == "purchase"
    assert order.supplier_id == test_supplier.id
    assert order.status == "pending"
    assert order.total_amount == 899.90
    
    # TC-ORD-02: Create sale order
    order = orders.create_order(
        type="sale",
        supplier_id=test_supplier.id,
        items=items
    )
    assert order.type == "sale"
    
    # TC-ORD-03: Invalid order type
    with pytest.raises(OrderError):
        orders.create_order(
            type="invalid",
            supplier_id=test_supplier.id,
            items=items
        )

def test_complete_order(test_product, test_supplier):
    """Test order completion."""
    initial_quantity = test_product.quantity
    items = [{
        "product_id": test_product.id,
        "quantity": 10,
        "price": 89.99
    }]
    
    # TC-ORD-04: Complete purchase order
    purchase = orders.create_order(
        type="purchase",
        supplier_id=test_supplier.id,
        items=items
    )
    orders.complete_order(purchase.id)
    updated_product = products.get_product(test_product.id)
    assert updated_product.quantity == initial_quantity + 10
    
    # TC-ORD-05: Complete sale order
    sale = orders.create_order(
        type="sale",
        supplier_id=test_supplier.id,
        items=items
    )
    orders.complete_order(sale.id)
    updated_product = products.get_product(test_product.id)
    assert updated_product.quantity == initial_quantity
    
    # TC-ORD-06: Complete non-existent order
    with pytest.raises(OrderError):
        orders.complete_order(999999)

def test_cancel_order(test_product, test_supplier):
    """Test order cancellation."""
    items = [{
        "product_id": test_product.id,
        "quantity": 10,
        "price": 89.99
    }]
    
    # TC-ORD-07: Cancel pending order
    order = orders.create_order(
        type="purchase",
        supplier_id=test_supplier.id,
        items=items
    )
    cancelled = orders.cancel_order(order.id)
    assert cancelled.status == "cancelled"
    
    # TC-ORD-08: Cancel completed order
    order = orders.create_order(
        type="purchase",
        supplier_id=test_supplier.id,
        items=items
    )
    orders.complete_order(order.id)
    with pytest.raises(OrderError):
        orders.cancel_order(order.id)
    
    # TC-ORD-09: Cancel non-existent order
    with pytest.raises(OrderError):
        orders.cancel_order(999999)

def test_list_orders(test_product, test_supplier):
    """Test order listing."""
    items = [{
        "product_id": test_product.id,
        "quantity": 10,
        "price": 89.99
    }]
    
    # TC-ORD-10: List all orders
    orders.create_order("purchase", test_supplier.id, items)
    orders.create_order("sale", test_supplier.id, items)
    all_orders = orders.list_orders()
    assert len(all_orders) >= 2
    
    # TC-ORD-11: List filtered orders
    purchase_orders = orders.list_orders(type="purchase")
    assert all(o.type == "purchase" for o in purchase_orders)
    
    sale_orders = orders.list_orders(type="sale")
    assert all(o.type == "sale" for o in sale_orders)