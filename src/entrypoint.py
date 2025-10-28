"""Entry point for the IMS application."""
import os
from dotenv import load_dotenv
from ims.database import init_db
from ims.utils import setup_environment
from ims.cli import cli

def main():
    """Initialize and run the IMS application."""
    # Load environment variables
    load_dotenv()
    
    # Setup application environment
    setup_environment()
    
    # Initialize database
    init_db()
    
    # Run CLI
    cli()

if __name__ == "__main__":
    main()