



from pathlib import Path
import pandas as pd

PATH = Path(__file__).parent.parent / "DATA" / "raw.csv"

#Load data from raw.csv into the database.
def load_data(conn):
    df = pd.read_csv(PATH)
    df.to_sql("records", conn, if_exists="replace", index=False)
    print(f"Loaded {len(df)} rows into the database.")

#Retrieve all records from the database.
def get_all_records(conn):
    df = pd.read_sql("SELECT * FROM records", conn)
    return df

#Count the records in the database.
def count_records(conn):
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM records")
    return cursor.fetchone()[0]


# Get the names of all columns in the records table
def get_columns(conn):
    cursor = conn.cursor()
    cursor.execute("PRAGMA table_info(records)")
    return [row[1] for row in cursor.fetchall()]

#Search for text within a selected column.
def search_records(conn, column, search_text):
    columns = get_columns(conn)

    if column not in columns:
        raise ValueError("Invalid column name")

    query = f'SELECT * FROM records WHERE CAST("{column}" AS TEXT) LIKE ?'
    return pd.read_sql(query, conn, params=(f"%{search_text}%",))

# Add a new record to the database
def add_record(conn, values):
    columns = list(values.keys())
    placeholders = ", ".join(["?"] * len(columns))
    column_names = ", ".join(f'"{c}"' for c in columns)

    query = f"INSERT INTO records ({column_names}) VALUES ({placeholders})"

    conn.execute(query, list(values.values()))
    conn.commit()


# Update one value in a record
def update_record(conn, row_id, column, new_value):
    if column not in get_columns(conn):
        raise ValueError("Invalid column name")

    cursor = conn.execute(
        f'UPDATE records SET "{column}" = ? WHERE rowid = ?',
        (new_value, row_id)
    )
    conn.commit()
    return cursor.rowcount > 0


#  Delete one record from the database
def delete_record(conn, row_id):
    cursor = conn.execute(
        "DELETE FROM records WHERE rowid = ?",
        (row_id,)
    )
    conn.commit()
    return cursor.rowcount > 0