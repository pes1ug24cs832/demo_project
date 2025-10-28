"""Test module for the products functionality."""
import pytest
from ims import products
from ims.products import ProductError

def test_create_product():
    """Test product creation."""
    # TC-PROD-01: Create product with valid data
    product = products.create_product(
        name="Test Product",
        sku="TEST001",
        price=99.99,
        description="Test description",
        quantity=10
    )
    assert product.name == "Test Product"
    assert product.sku == "TEST001"
    assert product.price == 99.99
    assert product.quantity == 10
    
    # TC-PROD-02: Create product with duplicate SKU
    with pytest.raises(ProductError):
        products.create_product(
            name="Another Product",
            sku="TEST001",
            price=49.99
        )

def test_get_product():
    """Test product retrieval."""
    # TC-PROD-03: Get existing product
    product = products.create_product(
        name="Get Test",
        sku="GET001",
        price=199.99
    )
    retrieved = products.get_product(product.id)
    assert retrieved.name == "Get Test"
    assert retrieved.sku == "GET001"
    
    # TC-PROD-04: Get non-existent product
    assert products.get_product(999999) is None

def test_update_product():
    """Test product update."""
    # TC-PROD-05: Update existing product
    product = products.create_product(
        name="Update Test",
        sku="UPDATE001",
        price=299.99
    )
    
    updated = products.update_product(
        product.id,
        name="Updated Name",
        price=399.99
    )
    assert updated.name == "Updated Name"
    assert updated.price == 399.99
    assert updated.sku == "UPDATE001"  # SKU shouldn't change
    
    # TC-PROD-06: Update non-existent product
    with pytest.raises(ProductError):
        products.update_product(999999, name="New Name")

def test_delete_product():
    """Test product deletion."""
    # TC-PROD-07: Delete existing product
    product = products.create_product(
        name="Delete Test",
        sku="DELETE001",
        price=49.99
    )
    
    products.delete_product(product.id)
    assert products.get_product(product.id) is None
    
    # TC-PROD-08: Delete non-existent product
    with pytest.raises(ProductError):
        products.delete_product(999999)

def test_adjust_stock():
    """Test stock adjustment."""
    # TC-PROD-09: Adjust stock levels
    product = products.create_product(
        name="Stock Test",
        sku="STOCK001",
        price=9.99,
        quantity=100
    )
    
    # Add stock
    updated = products.adjust_stock(product.id, 50)
    assert updated.quantity == 150
    
    # Remove stock
    updated = products.adjust_stock(product.id, -30)
    assert updated.quantity == 120
    
    # TC-PROD-10: Insufficient stock
    with pytest.raises(ProductError):
        products.adjust_stock(product.id, -150)

def test_search_products():
    """Test product search."""
    # TC-PROD-11: Search by name
    products.create_product(name="Search Product", sku="SEARCH001", price=19.99)
    results = products.search_products("Search")
    assert len(results) > 0
    assert any(p.name == "Search Product" for p in results)
    
    # TC-PROD-12: Search by SKU
    results = products.search_products("SEARCH001")
    assert len(results) > 0
    assert any(p.sku == "SEARCH001" for p in results)
    
    # TC-PROD-13: No results
    results = products.search_products("NonexistentProduct")
    assert len(results) == 0