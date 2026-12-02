WALKING_SPEED = 1.4
RAIN_WALKING_SPEED = 1.2


def haversine(lat1: float, lng1: float, lat2: float, lng2: float) -> float:
    raise NotImplementedError


def route_distance(graph, path: list[int]) -> float:
    raise NotImplementedError


def eta_seconds(distance: float, speed: float = WALKING_SPEED) -> float:
    raise NotImplementedError
