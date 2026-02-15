#!/usr/bin/env python
"""Helper script to run database migrations."""

import os
import sys
from pathlib import Path

# Add the backend directory to the path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from alembic import command
from alembic.config import Config


def run_migrations():
    """Run all pending migrations."""
    # Get the directory containing this script
    backend_dir = Path(__file__).resolve().parent
    alembic_ini = backend_dir / "alembic.ini"
    
    # Create Alembic config
    alembic_cfg = Config(str(alembic_ini))
    
    # Run migrations
    print("Running database migrations...")
    try:
        command.upgrade(alembic_cfg, "head")
        print("✓ Migrations completed successfully!")
        print("\nDatabase tables created:")
        print("  - schemes (government schemes)")
        print("  - educational_resources")
        print("  - job_listings")
        print("  - user_sessions")
        print("\nSeed data inserted:")
        print("  - 10 government schemes")
        print("  - 10 educational resources")
        print("  - 10 job listings")
    except Exception as e:
        print(f"✗ Migration failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    run_migrations()
