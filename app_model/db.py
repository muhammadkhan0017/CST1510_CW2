


import sqlite3

from pathlib import Path

DB_PATH = Path(__file__).parent.parent/ "DATA" / "app.db"



def connect_database(db_path=DB_PATH):
    #conncet to SQLite Datatbase
    conn = sqlite3.connect(db_path)
    return conn