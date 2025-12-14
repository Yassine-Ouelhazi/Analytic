"""Create the application database and user using an admin DB connection.

Usage:
  - Set `ADMIN_DATABASE_URL` in your environment (root/admin connection URL)
  - Optionally set `APP_DB`, `APP_USER`, `APP_PASSWORD`, `APP_USER_HOST`
  - Run: `python -m src.db_setup` or `python src/db_setup.py`

Notes:
  - This script requires an admin account (root) to create databases and users.
  - In production use a secrets manager for admin credentials; do NOT commit secrets.
"""
from __future__ import annotations

import os
from typing import Tuple
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

def get_db_env_vars() -> Tuple[str, str, str, str, str]:
    """
        Retrieve DB config from environment variables.
        
    """
    admin_url = os.getenv("ADMIN_DATABASE_URL")
    app_db = os.getenv("APP_DB", "analytic_db")
    app_user = os.getenv("APP_USER", "app_user")
    app_password = os.getenv("APP_PASSWORD")
    app_user_host = os.getenv("APP_USER_HOST", "localhost")

    if not admin_url:
        raise RuntimeError(
            "ADMIN_DATABASE_URL is required when RUN_DB_SETUP is enabled")
    if not app_password:
        raise RuntimeError(
            "APP_PASSWORD is required when RUN_DB_SETUP is enabled")
    
    return admin_url, app_db, app_user, app_password, app_user_host


def create_db_and_user(admin_url: str, db_name: str, user: str, password: str, host: str = "localhost") -> None:
    """Idempotently create a database and a user, grant privileges.

    This uses SQL statements that are supported by MariaDB/MySQL:
      - CREATE DATABASE IF NOT EXISTS
      - CREATE USER IF NOT EXISTS
      - ALTER USER to set password (works if user exists)
      - GRANT privileges

    Warning: identifiers are interpolated into SQL; values should come from trusted env/config.
    """
    engine = create_engine(admin_url, future=True)

    # SQl statements difinitions
    create_db_sql = f"CREATE DATABASE IF NOT EXISTS `{db_name}` CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;"
    # Note: using parameter binding for password below where possible, but identifiers must be formatted
    create_user_sql = f"CREATE USER IF NOT EXISTS '{user}'@'{host}' IDENTIFIED BY :pwd;"
    alter_user_sql = f"ALTER USER '{user}'@'{host}' IDENTIFIED BY :pwd;"
    grant_sql = f"GRANT ALL PRIVILEGES ON `{db_name}`.* TO '{user}'@'{host}';"
    flush_sql = "FLUSH PRIVILEGES;"

    with engine.begin() as conn:
        conn.execute(text(create_db_sql))
        # Try to create user if not exists
        try:
            # print(f"conn.execute(text(create_user_sql), {{'pwd': password}})") # debug line
            conn.execute(text(create_user_sql), {"pwd": password})
        except Exception:
            # Some older servers/privileges may not allow CREATE USER IF NOT EXISTS with IDENTIFIED BY bind
            # Fall back to CREATE USER without binding (less safe if input is untrusted)
            conn.execute(
                text(f"CREATE USER IF NOT EXISTS '{user}'@'{host}' IDENTIFIED BY '{password}';"))
        # Ensure the password is set/updated (ignore if it fails, as user might already be set)
        try:
            conn.execute(text(alter_user_sql), {"pwd": password})
        except Exception:
            # ALTER USER might fail if user exists with different privileges; skip since password is likely set
            pass
        conn.execute(text(grant_sql))
        conn.execute(text(flush_sql))
        print("Database and user setup complete.")
    # engine created DB, user, and granted privileges successfully


def run_db_setup():
    """
    High-lvl fn to run the entier DB setup using environment variables.
    this si the main setup function called by main()
    
    """
    print("Starting DB setup...")
    admin_url, app_db, app_user, app_password, app_user_host = get_db_env_vars()
    print("env loaded")
    create_db_and_user(admin_url, app_db, app_user, app_password, app_user_host)
    print("DB setup finished.")
    
    # Optionally create tables from ORM models if enabled
    if os.getenv("CREATE_TABLES", "").lower() in ("1", "true", "yes"):
        from src.api.db.db_session import create_tables
        print("Cheking tables...")
        create_tables()
        print("Tables Checked.")
    

def main() -> None:
    """Standalone script to run DB setup."""
    run_db_setup()
    print("Done. Update DATABASE_URL for your app to use the created credentials.")


if __name__ == "__main__":
    main()
