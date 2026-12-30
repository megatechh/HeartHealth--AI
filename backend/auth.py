import re
import bcrypt
from backend.database import get_conn

def create_user(name: str, email: str, password: str):
    name, email = name.strip(), email.strip().lower()
    if not name:
        return False, "Please enter your name."
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        return False, "Please enter a valid email address."
    if len(password) < 8:
        return False, "Password must contain at least 8 characters."
    hashed = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
    try:
        with get_conn() as con:
            cur = con.execute(
                "INSERT INTO users(name,email,password_hash) VALUES(?,?,?)",
                (name, email, hashed)
            )
            return True, {"id": cur.lastrowid, "name": name, "email": email}
    except Exception as exc:
        if "UNIQUE" in str(exc).upper():
            return False, "An account with this email already exists."
        return False, "Could not create the account. Please try again."

def authenticate(email: str, password: str):
    with get_conn() as con:
        row = con.execute(
            "SELECT id,name,email,password_hash FROM users WHERE email=?",
            (email.strip().lower(),)
        ).fetchone()
    if not row:
        return None
    try:
        valid = bcrypt.checkpw(password.encode("utf-8"), row["password_hash"])
    except (ValueError, TypeError):
        valid = False
    if not valid:
        return None
    return {"id": row["id"], "name": row["name"], "email": row["email"]}
