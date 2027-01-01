import sqlite3

DB_PATH = "campus.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    return conn


def init_db():
    conn = get_connection()
    conn.execute(
        "CREATE TABLE IF NOT EXISTS users ("
        "id INTEGER PRIMARY KEY, "
        "username TEXT UNIQUE, "
        "password_hash BLOB)"
    )
    conn.execute(
        "CREATE TABLE IF NOT EXISTS sessions (" \
        "token_hash TEXT    PRIMARY KEY," \
        "user_id INTEGER, " \
        "expires_at INTEGER)"
    )
    conn.execute(
        "CREATE TABLE IF NOT EXISTS friends(" \
        "user_id INTEGER, " \
        "friend_id INTEGER, " \
        "PRIMARY KEY (user_id, friend_id))"
    )
    conn.execute(
        "CREATE TABLE IF NOT EXISTS locations (" \
        "user_id INTEGER PRIMARY KEY, " \
        "lat REAL, " \
        "lng REAL, " \
        "updated_at INTEGER)"
    )
    conn.commit()
    conn.close()
