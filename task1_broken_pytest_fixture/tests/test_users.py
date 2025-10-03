
from app.users import create_user, count_users
from sqlalchemy import text

def test_count_empty(conn):
    assert count_users(conn) == 0

def test_insert_and_count(conn):
    create_user(conn, 1, "a@x")
    create_user(conn, 2, "b@x")
    assert count_users(conn) == 2

def test_unique_constraint(conn):
    create_user(conn, 1, "a@x")
    try:
        create_user(conn, 1, "dup@x")
    except Exception:
        pass
    assert conn.execute(text("SELECT COUNT(*) FROM users WHERE id=1")).scalar_one() == 1
