from fastapi import APIRouter, Header
from pydantic import BaseModel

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


def current_user(authorization: str = Header(default="")) -> int:
    raise NotImplementedError


@router.post("/register")
def register(credentials: Credentials):
    raise NotImplementedError


@router.post("/login")
def login(credentials: Credentials):
    raise NotImplementedError


@router.post("/friends")
def add_friend(request: FriendRequest, authorization: str = Header(default="")):
    raise NotImplementedError


@router.get("/friends")
def list_friends(authorization: str = Header(default="")):
    raise NotImplementedError


@router.post("/location")
def update_location(location: Location, authorization: str = Header(default="")):
    raise NotImplementedError
