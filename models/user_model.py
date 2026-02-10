# models/user_model.py
from db.database import get_db

def get_user_by_username(username: str):
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute(
        "SELECT * FROM users WHERE username=%s",
        (username,)
    )
    return cursor.fetchone()

def create_user(username: str, password: str):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO users (username, password) VALUES (%s, %s)",
        (username, password)
    )
    db.commit()

def get_users():
    db = get_db()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT id, username FROM users")
    users = cursor.fetchall()

    cursor.close()
    db.close()

    return users
