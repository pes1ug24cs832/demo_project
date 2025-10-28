"""Command Line Interface for the IMS application."""
import click
from typing import Optional
from . import auth, products, suppliers, orders, backup
from .utils import create_table, handle_error, confirm_action, log_activity

# Click group for all IMS commands
@click.group()
def cli():
    """Inventory Management System CLI."""
    pass

# Authentication commands
@cli.group()
def user():
    """User management commands."""
    pass

@user.command()
@click.argument('username')
@click.password_option()
@click.option('--admin', is_flag=True, help='Create admin user')
def create(username: str, password: str, admin: bool):
    """Create a new user."""
    try:
        role = auth.UserRole.ADMIN if admin else auth.UserRole.USER
        auth.create_user(username, password, role)
        click.echo(f"User {username} created successfully")
        log_activity("user_create", {"username": username, "role": role.value})
    except Exception as e:
        handle_error(e, "Failed to create user")

# Product commands
@cli.group()
def product():
    """Product management commands."""
    pass

@product.command()
@click.argument('name')
@click.argument('sku')
@click.argument('price', type=float)
@click.option('--description', help='Product description')
@click.option('--quantity', type=int, default=0, help='Initial stock quantity')
def add(name: str, sku: str, price: float, description: Optional[str], quantity: int):
    """Add a new product."""
    try:
        product = products.create_product(name, sku, price, description, quantity)
        click.echo(f"Product {product.name} added successfully")
        log_activity("product_add", {"sku": sku, "name": name})
    except Exception as e:
        handle_error(e, "Failed to add product")

@product.command()
def list():
    """List all products."""
    try:
        all_products = products.list_products()
        create_table(
            ["ID", "SKU", "Name", "Price", "Quantity"],
            [[p.id, p.sku, p.name, p.price, p.quantity] for p in all_products],
            "Products"
        )
    except Exception as e:
        handle_error(e, "Failed to list products")

# Supplier commands
@cli.group()
def supplier():
    """Supplier management commands."""
    pass

@supplier.command()
@click.argument('name')
@click.option('--contact', help='Contact person name')
@click.option('--email', help='Email address')
@click.option('--phone', help='Phone number')
@click.option('--address', help='Physical address')
def add(name: str, contact: Optional[str], email: Optional[str],
        phone: Optional[str], address: Optional[str]):
    """Add a new supplier."""
    try:
        supplier = suppliers.create_supplier(name, contact, email, phone, address)
        click.echo(f"Supplier {supplier.name} added successfully")
        log_activity("supplier_add", {"name": name})
    except Exception as e:
        handle_error(e, "Failed to add supplier")

# Order commands
@cli.group()
def order():
    """Order management commands."""
    pass

@order.command()
@click.argument('type', type=click.Choice(['purchase', 'sale']))
@click.argument('supplier_id', type=int)
@click.option('--items', required=True, help='Items in format: product_id,quantity,price;...')
def create(type: str, supplier_id: int, items: str):
    """Create a new order."""
    try:
        # Parse items string into list of dictionaries
        items_list = []
        for item in items.split(';'):
            pid, qty, price = map(float, item.split(','))
            items_list.append({
                'product_id': int(pid),
                'quantity': int(qty),
                'price': price
            })
        
        order = orders.create_order(type, supplier_id, items_list)
        click.echo(f"{type.capitalize()} order #{order.id} created successfully")
        log_activity("order_create", {
            "type": type,
            "supplier_id": supplier_id,
            "total_amount": order.total_amount
        })
    except Exception as e:
        handle_error(e, "Failed to create order")

# Backup commands
@cli.group()
def backup_cmd():
    """Backup management commands."""
    pass

@backup_cmd.command(name='create')
def create_backup():
    """Create a new backup."""
    try:
        backup_path = backup.create_backup()
        click.echo(f"Backup created successfully at {backup_path}")
        log_activity("backup_create", {"path": backup_path})
    except Exception as e:
        handle_error(e, "Failed to create backup")

@backup_cmd.command(name='restore')
@click.argument('backup_path')
def restore_backup_cmd(backup_path: str):
    """Restore from a backup."""
    if confirm_action("Are you sure you want to restore from backup?"):
        try:
            backup.restore_backup(backup_path)
            click.echo("Backup restored successfully")
            log_activity("backup_restore", {"path": backup_path})
        except Exception as e:
            handle_error(e, "Failed to restore backup")