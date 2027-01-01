from backend.header import OUT_FILE
from backend.graphGeojson import edges, nodes, haversine
from backend.weather import current
import os
import json

SURFACE_FACTORS = {
    "concrete": 1.4,
    "unknown": 1.0
}

HIGHWAY_FACTORS = {
    "footway": 2.0,
    "path": 1.8,
    "service": 1.8,
    "custom": 0.5
}

def getWeight(edge: dict, is_raining: bool=False, rain_mm: float=0.0):
    weight = edge["distance"]
    weight *= SURFACE_FACTORS.get(edge["surface"], 1.0)
    weight *= HIGHWAY_FACTORS.get(edge["highway"], 1.0)

    if edge["osm_id"] == "custom":
        weight *= 10.0 # Custom edges are less preferred

    # Check for uncovered walkways during rain
    if is_raining and not edge["covered"]:
        # Scale penalty from baseline of 1.4, 
        # +0.2 penalty/mm, up to 3.0
        penalty = min(1.4 + (rain_mm * 0.2), 3.0)
        weight *= penalty
    return weight




is_raining = True if current["weather_code"] >= 51 else False
rain_mm = current["rain"]
def getGraph(edges=edges, is_raining: bool=is_raining, rain_mm: float=rain_mm) -> dict[str,dict[str, float]] :
    graph: dict[str, dict[str, float]] = {}

    for edge in edges:
        u = edge["from_node"]
        v = edge["to_node"]
        weight = getWeight(edge, is_raining, rain_mm)

        if not graph.get(u):
            graph[u] = {}
        if not graph.get(v):
            graph[v] = {}


        if v not in graph[u] or weight < graph[u][v]:
            graph[u][v] = weight
        if u not in graph[v] or weight < graph[v][u]:
            graph[v][u] = weight

    return graph

filePath = os.path.join(OUT_FILE, "graph.json")
def exportGraphJson(outPath=filePath):
    graph = getGraph()
    with open(outPath, mode="w", encoding="utf-8") as f:
        json.dump(graph, f, ensure_ascii=False, indent=2)

def dijkstra(graph, start:str, end:str):
    import heapq

    distances = {node: float("inf") for node in graph}
    distances[start] = 0.0

    # Track passed nodes by their previous nodes (neighbor)
    previous = {node: None for node in graph}

    queue = [(0, start)]

    while queue:
        current_distance, current_node = heapq.heappop(queue)

        if current_node == end:
            break
        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_node
                heapq.heappush(queue, (distance, neighbor))

    path = []
    node = end
    while node is not None:
        # Add node id to path if it has a parent node (neighbors)
        path.append(node)
        node = previous[node]

    # Reverse the order from end -> source, to source -> end
    path.reverse()

    #Check if found no path (path is empty) or start == end
    if not path or path[0] != start:
        return [], 0

    start_node = nodes.get(start)
    end_node = nodes.get(end)
    lat1, lon1 = start_node[0], start_node[1]
    lat2, lon2 = end_node[0], end_node[1]
    m_dist = haversine(lat1, lon1, lat2, lon2) * 1000  # Convert km to meters
    eta = calculateETA(m_dist)
    return path, m_dist, eta

def calculateETA(distances):
    # Average walking speed in meters per second
    average_walking_speed = 1.4  # m/s

    # Calculate ETA in seconds
    eta_seconds = distances / average_walking_speed

    # Convert seconds to minutes and round up
    eta_minutes = int(eta_seconds / 60) + (1 if eta_seconds % 60 > 0 else 0)

    return eta_minutes