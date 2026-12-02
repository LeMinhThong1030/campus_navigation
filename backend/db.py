import sqlite3

DB_PATH = "campus.db"


def get_connection() -> sqlite3.Connection:
    raise NotImplementedError


def init_db() -> None:
    raise NotImplementedError
