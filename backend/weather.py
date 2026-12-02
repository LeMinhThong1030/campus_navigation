CAMPUS_LAT = 11.1065
CAMPUS_LNG = 106.6136
CACHE_SECONDS = 900


def current_weather() -> dict:
    raise NotImplementedError


def is_raining() -> bool:
    raise NotImplementedError


def edge_cost(edge: dict, raining: bool) -> float:
    raise NotImplementedError
