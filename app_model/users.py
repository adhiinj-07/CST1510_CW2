import bcrypt
import sqlite3
from pathlib import Path
PATH=Path(__file__).parent / 'DATA' /  'user.txt'
DB_FILE=Path(__file__).parent / 'DATA' /  'app.db'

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
    """add a new user.Returns (True orFalse,a message)"""
    hash = hash_password(password)
    add_user_to_db(conn, username, hash)
    return True, "Registration successful."

def get_user_from_db(conn, username):
    curr = conn.cursor()
    curr.execute("SELECT * FROM users WHERE username=?", (username,))
    return curr.fetchone()




if __name__=="__main__":
    conn=connect_db()
    print(get_user_from_db(conn,"Ananya"))
  

    