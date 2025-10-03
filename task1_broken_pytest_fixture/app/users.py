
from sqlalchemy import text

def create_user(conn, user_id: int, email: str):
    conn.execute(text("INSERT INTO users(id, email) VALUES (:id, :email)"),
                 {"id": user_id, "email": email})

def count_users(conn) -> int:
    return conn.execute(text("SELECT COUNT(*) FROM users")).scalar_one()
