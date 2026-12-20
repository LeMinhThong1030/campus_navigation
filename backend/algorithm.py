import heapq

SURFACE_FACTORS = {
    "concrete": 1.4,
    "unknown": 1.0
}

HIGHWAY_FACTORS = {
    "footway": 1.0,
    "path": 1.2,
    "service": 1.4
}

def getWeight(edge: dict, is_raining: bool, rain_mm: float = 0.0):
    weight = edge["distance"]
    weight *= SURFACE_FACTORS.get(edge["surface"], 1.0)
    weight *= HIGHWAY_FACTORS.get(edge["highway"], 1.0)

    # Check for uncovered walkways during rain
    if is_raining and not edge["covered"]:
        # Scale penalty up to 3x for heavy rains.
        penalty = min(3.0, 1.4 + rain_mm * 0.2)
        weight *= penalty
    return weight

