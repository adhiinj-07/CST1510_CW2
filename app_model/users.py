import bcrypt
import sqlite3
from pathlib import Path
PATH=Path(__file__).parent / 'DATA' /  'user.txt'
DB_FILE = Path(__file__).resolve().parent.parent / "DATA" / "app.db"

def hash_password(password:str):
    binary_password=password.encode("utf-8")
    salt=bcrypt.gensalt()
    hash=bcrypt.hashpw(binary_password,salt)
    return hash.decode('utf-8')


def is_valid_password(password:str,hash:str):
    check_password=bcrypt.checkpw(password.encode('utf-8'),hash.encode('utf-8'))
    return check_password


def login_user(username:str,password:str):
    with open(PATH,"r") as f:
        for line in f:
            user,hash=line.strip().split(",")
            if user==username:
                if is_valid_password(password,hash):
                    print(f"User {username} logged in successfully.")
                    return True
                else:
                    print("invalid password")
                    return False



def connect_db(db_file=DB_FILE):
    """Connect to the SQLite database."""
    conn = sqlite3.connect(db_file)
    return conn

def create_user_table(conn):
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS users
                      (id INTEGER PRIMARY KEY AUTOINCREMENT,  
                       username TEXT UNIQUE NOT NULL,
                       password_hash TEXT NOT NULL)''')
    conn.commit()

def add_user_to_db(conn, username, password_hash):
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", (username, password_hash))
    conn.commit()

def register_user(conn, username, password):
    """Register a new user in SQLite."""

    username = username.strip()

    if not username:
        return False, "Username cannot be empty."

    if len(password) < 8:
        return False, "Password must be at least 8 characters."

    if get_user_from_db(conn, username) is not None:
        return False, "Username already exists."

    password_hash = hash_password(password)

    try:
        add_user_to_db(conn, username, password_hash)
        return True, "Registration successful."
    except sqlite3.IntegrityError:
        return False, "Username already exists."

def get_user_from_db(conn, username):
    curr = conn.cursor()
    curr.execute("SELECT * FROM users WHERE username=?", (username,))
    return curr.fetchone()

def login_user_db(conn, username, password):
    """Check login details using SQLite."""

    user = get_user_from_db(conn, username)

    if user is None:
        return False, "Wrong username or password."

    stored_hash = user[2]

    if is_valid_password(password, stored_hash):
        return True, "Welcome back!"

    return False, "Wrong username or password."


if __name__ == "__main__":
    conn = connect_db()

    username = input("Enter username: ")
    password = input("Enter password: ")

    success, message = login_user_db(conn, username, password)

    print(message)
    conn.close()
  

    