import sqlite3

def get_connection(db_name="data.db"):
    return sqlite3.connect(db_name)

def create_sample_table():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute (
        """
        Create Table if Not Exists sales(
        id integer primary key autoincrement,
        product Text,
        quantity integer,
        price Real)
        """
    )
    conn.commit()
    conn.close()