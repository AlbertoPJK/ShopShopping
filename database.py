"""
The file that holds the logic to
initialize and connect to the database.
"""

import os

from sqlalchemy import create_engine, inspect
from sqlalchemy.orm import DeclarativeBase, Session

# Creates the engine to connect with our database.
# Set echo=True to see every SQL statement SQLAlchemy runs.

DB_FILE = "shopshopping.db"

engine = create_engine(f"sqlite:///{DB_FILE}", echo=False)

# The session we use to talk to the database
session = Session(engine)


# Base is the class all of our models will extend
class Base(DeclarativeBase):
    pass


def schema_is_current():
    """True if the existing database file has every table and column the models define."""
    inspector = inspect(engine)
    for table in Base.metadata.sorted_tables:
        if not inspector.has_table(table.name):
            return False
        existing = {c["name"] for c in inspector.get_columns(table.name)}
        if not {c.name for c in table.columns} <= existing:
            return False
    return True


def init_db():
    """
    Creates all of the tables and fills them with the seed data. models must be
    imported first so that every class is registered on Base.metadata.

    The database only holds generated seed data, so if an existing file was built
    from an older schema (e.g. it is missing a column), it is deleted and rebuilt.
    """
    import models
    from seed import seed_db

    if os.path.exists(DB_FILE):
        if schema_is_current():
            return
        engine.dispose()
        os.remove(DB_FILE)

    Base.metadata.create_all(engine)
    with Session(engine) as session:
        seed_db(session)
