"""Test module for the suppliers functionality."""
import pytest
from ims import suppliers
from ims.suppliers import SupplierError

def test_create_supplier():
    """Test supplier creation."""
    # TC-SUP-01: Create supplier with all fields
    supplier = suppliers.create_supplier(
        name="Test Supplier",
        contact_name="John Doe",
        email="john@supplier.com",
        phone="1234567890",
        address="123 Test St"
    )
    assert supplier.name == "Test Supplier"
    assert supplier.contact_name == "John Doe"
    assert supplier.email == "john@supplier.com"
    
    # TC-SUP-02: Create supplier with minimal fields
    supplier = suppliers.create_supplier(name="Minimal Supplier")
    assert supplier.name == "Minimal Supplier"
    assert supplier.contact_name is None
    assert supplier.email is None

def test_get_supplier():
    """Test supplier retrieval."""
    # TC-SUP-03: Get existing supplier
    supplier = suppliers.create_supplier(
        name="Get Supplier",
        contact_name="Jane Smith"
    )
    retrieved = suppliers.get_supplier(supplier.id)
    assert retrieved.name == "Get Supplier"
    assert retrieved.contact_name == "Jane Smith"
    
    # TC-SUP-04: Get non-existent supplier
    assert suppliers.get_supplier(999999) is None

def test_update_supplier():
    """Test supplier update."""
    # TC-SUP-05: Update existing supplier
    supplier = suppliers.create_supplier(
        name="Update Supplier",
        contact_name="Update Contact"
    )
    
    updated = suppliers.update_supplier(
        supplier.id,
        name="Updated Name",
        email="new@email.com"
    )
    assert updated.name == "Updated Name"
    assert updated.contact_name == "Update Contact"
    assert updated.email == "new@email.com"
    
    # TC-SUP-06: Update non-existent supplier
    with pytest.raises(SupplierError):
        suppliers.update_supplier(999999, name="New Name")

def test_delete_supplier():
    """Test supplier deletion."""
    # TC-SUP-07: Delete existing supplier
    supplier = suppliers.create_supplier(
        name="Delete Supplier"
    )
    
    suppliers.delete_supplier(supplier.id)
    assert suppliers.get_supplier(supplier.id) is None
    
    # TC-SUP-08: Delete non-existent supplier
    with pytest.raises(SupplierError):
        suppliers.delete_supplier(999999)

def test_search_suppliers():
    """Test supplier search."""
    # TC-SUP-09: Search by name
    suppliers.create_supplier(
        name="Search Supplier",
        contact_name="Search Contact"
    )
    
    results = suppliers.search_suppliers("Search")
    assert len(results) > 0
    assert any(s.name == "Search Supplier" for s in results)
    
    # TC-SUP-10: Search by contact name
    results = suppliers.search_suppliers("Search Contact")
    assert len(results) > 0
    assert any(s.contact_name == "Search Contact" for s in results)
    
    # TC-SUP-11: No results
    results = suppliers.search_suppliers("NonexistentSupplier")
    assert len(results) == 0