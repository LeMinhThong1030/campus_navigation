import sqlite3

import bcrypt
from fastapi import APIRouter, HTTPException, Header
from pydantic import BaseModel

import hashlib
import secrets
import time

from backend import db

router = APIRouter()


class Credentials(BaseModel):
    username: str
    password: str


class FriendRequest(BaseModel):
    username: str


class Location(BaseModel):
    lat: float
    lng: float


def hash_password(password: str) -> bytes:
    raise NotImplementedError


def verify_password(password: str, hashed: bytes) -> bool:
    raise NotImplementedError


def create_session(user_id: int) -> str:
    raise NotImplementedError


def current_user(authorization: str = Header(default="")):
    token = authorization.removeprefix("Bearer ")
    token_hash = hashlib.sha256(token.encode()).hexdigest()
    conn = db.get_connection()
    row = conn.execute(
        "SELECT user_id FROM sessions WHERE token_hash = ? AND expires_at > ?",
        (token_hash, int(time.time())),
    ).fetchone()
    conn.close()
    if row is None:
        raise HTTPException(401, "Not logged in")
    return row[0]

@router.post("/register")
def register(credentials: Credentials):
    password = credentials.password.encode()
    if len(password) < 8 or len(password) > 72:
        raise HTTPException(422, "Password must be 8 to 72 bytes")
    hashed = bcrypt.hashpw(password, bcrypt.gensalt())
    conn = db.get_connection()
    try:
        conn.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)",
            (credentials.username.lower(), hashed),
        )
        conn.commit()
    except sqlite3.IntegrityError:
        raise HTTPException(409, "Username taken")
    finally:
        conn.close()
    return {"username": credentials.username.lower()}


@router.post("/login")
def login(credentials: Credentials):
    conn = db.get_connection()
    row = conn.execute(
        "SELECT id, password_hash FROM users WHERE username = ?",
        (credentials.username.lower(),),
    ).fetchone()
    conn.close()
    password = credentials.password.encode()
    #fail if: no such user, password too long, or password doesn't match
    if row is None or len(password) > 72 or not bcrypt.checkpw(password, row[1]):
        raise HTTPException(401, "Wrong username or password")
    return {"token": create_session(row[0])}


@router.post("/friends")
def add_friend(request: FriendRequest, authorization: str = Header(default="")):
    user_id = current_user(authorization)
    conn = db.get_connection()
    row = conn.execute(
        "SELECT id FROM users WHERE username = ?",
        (request.username.lower(),),
    ).fetchone()
    if row is None or row[0] == user_id:
        conn.close()
        raise HTTPException(400, "Invalid username")
    conn.execute(
        "INSERT OR IGNORE INTO friends VALUES (?, ?)", (user_id, row[0])
    )
    conn.commit()
    conn.close()
    return{"ok": True}


@router.get("/friends")
def list_friends(authorization: str = Header(default="")):
    user_id = current_user(authorization)
    conn = db.get_connection()
    rows = conn.execute(
        "SELECT users.username, locations.lat, locations.lng "\
        "FROM friends AS mine " \
        "JOIN friends AS theirs ON theirs.user_id = mine.friend_id " \
        "AND theirs.friend_id = mine.user_id " \
        "JOIN users ON users.id = mine.friend_id "\
        "LEFT JOIN locations ON locations.user_id = users.id "\
        "AND locations.updated_at > ? "
        "WHERE mine.user_id = ?",
        (int(time.time()) - 300, user_id),
    ).fetchall()
    conn.close()
    return [{"username": r[0], "lat": r[1], "lng": r[2]} for r in rows]


@router.post("/location")
def update_location(location: Location, authorization: str = Header(default="")):
    user_id = current_user(authorization)
    conn = db.get_connection()
    conn.execute(
        "INSERT OR REPLACE INTO locations VALUES (?, ?, ?, ?)",
        (user_id, location.lat, location.lng, int(time.time())),
    )
    conn.commit()
    conn.close()
    return {"ok": True}

@router.delete("/location")
def stop_sharing(authorization: str = Header(default="")):
    user_id = current_user(authorization)
    conn = db.get_connection()
    conn.execute("DELETE FROM locations WHERE user_id = ?", (user_id,))
    conn.commit()
    conn.close()
    return {"ok": True}

router.add_api_route("/register", register, methods=["POST"], status_code=201)

def create_session(user_id):
    token = secrets.token_urlsafe(32)
    token_hash = hashlib.sha256(token.encode()).hexdigest()
    expires_at = int(time.time()) + 7 * 24 * 3600
    conn = db.get_connection()
    conn.execute(
        "INSERT INTO sessions VALUES (?, ?, ?)",
        (token_hash, user_id, expires_at),
    )
    conn.commit()
    conn.close()
    return token

router.add_api_route("/login", login, methods=["POSTS"])