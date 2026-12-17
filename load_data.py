import bcrypt
import sqlite3
from pathlib import Path
PATH=Path(__file__).parent / 'DATA' /  'user.txt'
DB_FILE=Path(__file__).parent / 'DATA' /  'app.db'

def generate_hash(password):
    """turn a password into a bcrypt hash(returned as a text). """
    byte_password=password.encode("utf-8")
    salt=bcrypt.gensalt()
    hash=bcrypt.hashpw(byte_password,salt)
    return hash.decode('utf-8')


def is_valid_password(password,hashed):
    """True if the password matches the stored hash"""
    return bcrypt.checkpw(password.encode('utf-8'),hashed.encode('utf-8'))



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
    cursor.execute(
        "INSERT INTO users (username, password_hash) VALUES (?, ?)",
        (username, password_hash)
    )
    conn.commit()
    print(f"User {username} added to the database.")

def register_user(conn, username, password):
    """add a new user.Returns (True orFalse,a message)"""
    hash = hash_password(password)
    add_user_to_db(conn, username, hash)
    return True, "Registration successful."

def get_user_from_db(conn, username):
    curr = conn.cursor()
    curr.execute("SELECT * FROM users WHERE username=?", (username,))
    return curr.fetchone()

def login_user(username,password):
    """check a username and password.returns (True or False, a message)"""
    _, user_name,user_hash=get_user_from_db(conn,username)
    if user_name == username and is_valid_hash(password,user_hash):
        return True,"welcome back."
    return False,"wrong username or password."




if __name__=="__main__":
    conn=connect_db()
    hash=generate_hash("bob123")
    add_user_to_db(conn,"bob",hash)

    

    