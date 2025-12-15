# alembic/env.py

import sqlmodel
from src.api.events.models import *  # import all your SQLModel models here
from sqlmodel import SQLModel
from logging.config import fileConfig
from sqlalchemy import engine_from_config
from sqlalchemy import pool
from alembic import context
import os
from dotenv import load_dotenv

# --- ADD THIS SECTION ---
# This is the new part where we connect Alembic to your application.
# --------------------------------
# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.
config = context.config


# 1. Load environment variables from your .env file
load_dotenv()

# 2. Import your SQLModel metadata.
# For Alembic to know what your tables look like, it needs to import your models.
# We'll import all models from a central place.
# Make sure you have a file at `src/models/__init__.py` that imports all your SQLModel classes.
# For example: from .user import User; from .event import Event; etc.

# 3. Get the database URL from the environment and give it to Alembic.
# Alembic will use this URL to connect to your database.
# We use the DATABASE_URL because that's the URL for the app's specific database.
database_url = os.getenv("DATABASE_URL")
if not database_url:
    raise RuntimeError("DATABASE_URL is not set. Alembic cannot run.")


# This line dynamically sets the URL that Alembic will use.
config.set_main_option("sqlalchemy.url", database_url)

# --- END OF NEW SECTION ---
# --------------------------------


# Interpret the config file for Python logging.
# This line sets up loggers basically.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# add your model's MetaData object here
# for 'autogenerate' support
# --- MODIFY THIS LINE ---
# We point Alembic to the SQLModel metadata we imported earlier.
target_metadata = SQLModel.metadata
# --- END OF MODIFICATION ---

# other values from the config, defined by the needs of env.py,
# can be acquired:
# my_important_option = config.get_main_option("my_important_option")
# ... etc.


def render_item(type_, obj, autogen_context):
    """
    Teach Alembic how to render SQLModel's AutoString type with a default length.
    This allows you to use `Optional[str] = None` in your models.
    """
    # Check if the object is an instance of the SQLModel AutoString type
    if type_ == 'type' and isinstance(obj, sqlmodel.sql.sqltypes.AutoString):
        # AutoString doesn't have a length, so we provide a sensible default for MySQL.
        # 255 is a common default length for VARCHAR columns.
        print(f"---> MATCH FOUND: Rendering AutoString as sa.String(length=255)")
        return "sa.String(length=255)"

    # For all other types, return False to let Alembic use its default logic
    return False

def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode.

    This configures the context with just a URL
    and not an Engine, though an Engine is acceptable
    here as well.  By skipping the Engine creation
    we don't even need a DBAPI to be available.

    Calls to context.execute() here emit the given string to the
    script output.

    """
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        render_item=render_item,
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode.

    In this scenario we need to create an Engine
    and associate a connection with the context.

    """
    
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    

    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata,
            render_item=render_item,
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()

'''
from logging.config import fileConfig

from sqlalchemy import engine_from_config
from sqlalchemy import pool

from alembic import context

# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.
config = context.config

# Interpret the config file for Python logging.
# This line sets up loggers basically.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# add your model's MetaData object here
# for 'autogenerate' support
# from myapp import mymodel
# target_metadata = mymodel.Base.metadata
target_metadata = None

# other values from the config, defined by the needs of env.py,
# can be acquired:
# my_important_option = config.get_main_option("my_important_option")
# ... etc.


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode.

    This configures the context with just a URL
    and not an Engine, though an Engine is acceptable
    here as well.  By skipping the Engine creation
    we don't even need a DBAPI to be available.

    Calls to context.execute() here emit the given string to the
    script output.

    """
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode.

    In this scenario we need to create an Engine
    and associate a connection with the context.

    """
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
'''