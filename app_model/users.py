
from pathlib import Path

import bcrypt

import sqlite3




#Turn a password into a bcrypt hash ,returned as text.
def generate_hash(password):
    byte_password = password.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(byte_password, salt)
    return hashed.decode("utf-8")

   #True if the password matches the stored hash.
def is_valid_hash(password, hashed):
    return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))





def add_user(conn, user_name, password):
    curr = conn.cursor()
    curr.execute(
        
        (user_name, generate_hash(password)) # "INSERT INTO users (username, password_hash) VALUES (?, ?)
    )
    conn.commit()


# Add a new user. Returns True or False, a message.
def register_user(conn, username, password):
    username = username.strip()

    if username == "" or "," in username:
        return False, # Username cannot be empty or contain a comma.

    if len(password) < 8:
        return False, #Password must be at least 8 characters.

    if get_user(conn, username):
        return False, # Username already exists.

    add_user(conn, username, password)

    return True, # Registered. You can log in now.


def get_user(conn, username):
    cursor = conn.cursor()
    cursor.execute(
        # SELECT * FROM users WHERE username = ?
        (username,)
    )
    return cursor.fetchone()

#Check a username and password. Returns True or False, a message.
def login_user(conn, username, password):
    user = get_user(conn, username.strip())
    if user is None:
        return False, "Wrong username or password."
    _, username, stored_hash, role = user
    if is_valid_hash(password, stored_hash):
        return True, "Welcome back!"
    return False, "Wrong username or password."




