"""
Shared fixtures for all test files in this folder.
pytest finds this file automatically, so test files
never need to import from it.
"""

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

import models  # noqa: F401  (registers every table on Base.metadata)
from database import Base
from seed import seed_db


@pytest.fixture
def session():
    """An empty in-memory database with every table created."""
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        yield session


@pytest.fixture(scope="session")
def seeded_session():
    """An in-memory database filled with the real seed data. Built once and shared; don't modify it."""
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        seed_db(session)
        yield session
