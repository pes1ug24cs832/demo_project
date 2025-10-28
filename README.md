# Inventory Management System (IMS)

A command-line based inventory management system for small businesses.

## Features

- Product management (add, update, delete, list, search)
- Supplier management
- Purchase and sales order processing
- Inventory tracking
- User authentication with role-based access
- Data backup and restore functionality
- Comprehensive logging
- SQLite database backend

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/inventory-management-system.git
cd inventory-management-system
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows
```

3. Install dependencies:
```bash
make init
```

## Usage

1. Start the CLI:
```bash
python src/entrypoint.py
```

2. First-time setup:
```bash
# Create an admin user
ims user create admin --admin
# Create a regular user
ims user create username
```

3. Basic commands:
```bash
# Product management
ims product add "Product Name" SKU001 99.99 --description "Description" --quantity 100
ims product list

# Supplier management
ims supplier add "Supplier Name" --contact "Contact Person" --email "email@example.com"

# Order management
ims order create purchase 1 --items "1,10,99.99"  # product_id,quantity,price
```

## Development

### Project Structure

```
src/
├── ims/
│   ├── __init__.py     # Models
│   ├── auth.py         # Authentication
│   ├── backup.py       # Backup functionality
│   ├── cli.py          # CLI commands
│   ├── database.py     # Database connection
│   ├── orders.py       # Order management
│   ├── products.py     # Product management
│   ├── suppliers.py    # Supplier management
│   └── utils.py        # Utilities
├── entrypoint.py       # Application entry point
tests/                  # Test files
docs/                   # Documentation
```

### Testing

Run tests with coverage:
```bash
make test
```

### Code Quality

1. Run linting:
```bash
make lint
```

2. Format code:
```bash
make format
```

### Docker

Build and run using Docker:
```bash
make docker-build
docker run -it --rm -v $(pwd)/data:/app/data ims-cli:latest
```

## Contributing

1. Create a feature branch:
```bash
git checkout -b feature/your-feature-name
```

2. Make your changes and commit using conventional commits:
```bash
git commit -m "feat: add new feature"
git commit -m "fix: resolve bug issue"
```

3. Push and create a Pull Request to the `develop` branch.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- PES University - Course UE23CS341A
- Project ID: P59
- Team: Idea_Forge