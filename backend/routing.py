from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class RouteRequest(BaseModel):
    start: str
    end: str
    accessible: bool = False


class RecalculateRequest(BaseModel):
    lat: float
    lng: float
    end: str
    accessible: bool = False


@router.get("/locations")
def list_locations():
    raise NotImplementedError


@router.post("/route")
def plan_route(request: RouteRequest):
    raise NotImplementedError


@router.post("/route/alternatives")
def plan_alternatives(request: RouteRequest):
    raise NotImplementedError


@router.post("/route/recalculate")
def recalculate_route(request: RecalculateRequest):
    raise NotImplementedError


@router.get("/weather")
def weather():
    raise NotImplementedError
