"""Utility functions for the IMS application."""
import logging
import os
from typing import Any, Dict, List, Optional
from datetime import datetime

from rich.console import Console
from rich.table import Table


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('ims.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)
console = Console()


def setup_environment() -> None:
    """Set up the application environment."""
    # Create required directories
    os.makedirs("data", exist_ok=True)
    os.makedirs("backups", exist_ok=True)
    os.makedirs("logs", exist_ok=True)


def validate_positive_number(value: float) -> bool:
    """Validate that a number is positive."""
    return value > 0


def validate_non_negative_number(value: float) -> bool:
    """Validate that a number is non-negative."""
    return value >= 0


def format_currency(amount: float) -> str:
    """Format amount as currency."""
    return f"₹{amount:,.2f}"


def create_table(
    headers: List[str],
    rows: List[List[Any]],
    title: Optional[str] = None
) -> None:
    """Create and display a rich table."""
    table = Table(title=title)

    # Add headers
    for header in headers:
        table.add_column(header)

    # Add rows
    for row in rows:
        table.add_row(*[str(cell) for cell in row])

    console.print(table)


def log_activity(
    action: str,
    details: Dict[str, Any],
    username: str = "system"
) -> None:
    """Log an activity with the given details."""
    logger.info(
        f"Action: {action} | User: {username} | "
        f"Details: {details} | Time: {datetime.utcnow()}"
    )


def handle_error(
    error: Exception,
    message: str = "An error occurred"
) -> None:
    """Handle and log an error."""
    logger.error(f"{message}: {str(error)}")
    console.print(f"[red]{message}[/red]")


def confirm_action(prompt: str) -> bool:
    """Ask for confirmation before proceeding with an action."""
    response = input(f"{prompt} (y/N): ").lower()
    return response == 'y'