import sqlite3
from datetime import datetime


def api_initialize_db(conn: sqlite3.Connection, _: tuple[...] = tuple()):
    """
    Initialize the database

    Arguments:
        conn (sqlite3.Connection): The database connection
        _ (tuple): empty arguments
    """

    assert isinstance(conn, sqlite3.Connection), "Expected sqlite3.Connection, got {}".format(type(conn))
    cursor = conn.cursor()

    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS days
                   (
                       id         INTEGER PRIMARY KEY AUTOINCREMENT,
                       date       TEXT NOT NULL UNIQUE,
                       table_name TEXT NOT NULL
                   )
                   """)

    cursor.close()
    return None

def __ensure_day_Table(conn: sqlite3.Connection):
    """Ensure today’s keystroke table exists. Return its name."""
    today = datetime.now().strftime("%Y-%m-%d")
    table_name = "keystrokes_" + today.replace("-", "")

    c = conn.cursor()
    c.execute("SELECT table_name FROM days WHERE date = ?", (today,))
    row = c.fetchone()
    if row is None:
        # Register this new day
        c.execute("INSERT INTO days (date, table_name) VALUES (?, ?)", (today, table_name))
        # Create the day’s keystroke table
        c.execute(f"""
            CREATE TABLE IF NOT EXISTS {table_name} (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ts TEXT NOT NULL,
                key TEXT
            )
        """)
        conn.commit()
    return table_name


def api_log_key(conn: sqlite3.Connection, props: tuple[str]):
    """
    Saves key to the database.

    Arguments:
        conn (sqlite3.Connection): The database connection
        props (tuple[str]): the key to be stored
    """


    assert isinstance(conn, sqlite3.Connection), "Expected sqlite3.Connection, got {}".format(type(conn))
    assert isinstance(props[0], str), "Expected str, got {}".format(type(props[0]))

    cursor = conn.cursor()
    key = props[0]

    ts = datetime.now().isoformat()
    table = __ensure_day_Table(conn)

    cursor.execute(f"INSERT INTO {table} (ts, key) VALUES (?, ?)", (ts, key))

