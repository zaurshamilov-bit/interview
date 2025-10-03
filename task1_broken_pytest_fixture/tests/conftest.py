
import os
import psycopg
import pytest
from sqlalchemy import create_engine, text

TEST_DSN = os.getenv("TEST_DSN", "postgresql://postgres:postgres@localhost:5432/postgres")

@pytest.fixture(scope="session")
def engine():
    return create_engine(TEST_DSN, echo=False, future=True)

@pytest.fixture(scope="function", autouse=True)
def db_setup(engine):
    with engine.connect() as conn:
        conn.execute(text("DROP TABLE IF EXISTS users"))
        conn.execute(text("CREATE TABLE users (id INT PRIMARY KEY, email TEXT NOT NULL)"))
        conn.commit()
        return conn

@pytest.fixture()
def conn(db_setup):
    return db_setup
