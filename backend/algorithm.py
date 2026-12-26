from backend import OUT_FILE
import os
import json

SURFACE_FACTORS = {
    "concrete": 1.4,
    "unknown": 1.0
}

HIGHWAY_FACTORS = {
    "footway": 1.0,
    "path": 1.2,
    "service": 1.4
}



def getWeight(edge: dict, is_raining: bool=False, rain_mm: float=0.0):
    weight = edge["distance"]
    weight *= SURFACE_FACTORS.get(edge["surface"], 1.0)
    weight *= HIGHWAY_FACTORS.get(edge["highway"], 1.0)

    # Check for uncovered walkways during rain
    if is_raining and not edge["covered"]:
        # Scale penalty from baseline of 1.4, 
        # +0.2 penalty/mm, up to 3.0
        penalty = min(1.4 + (rain_mm * 0.2), 3.0)
        weight *= penalty
    return weight

weathersPath = os.path.join(OUT_FILE, "weathers.json")
with open(weathersPath, mode="r", encoding="utf-8") as f:
    weathers = json.load(f).get("weathers", {})
current = weathers.get("current")

edgesPath = os.path.join(OUT_FILE, "edges.json")
with open(edgesPath, mode="r", encoding="utf-8") as f:
    edges = json.load(f).get("edges", [])

nodesPath = os.path.join(OUT_FILE, "nodes.json")
with open(nodesPath, mode="r", encoding="utf-8") as f:
    nodes = json.load(f)


# def dijkstra(graph : dict=nodes, source={}):
#     import heapq

#     distances = {node: float("inf") for node in graph}

#     for node in graph:
#         if source.get("node_id") == node:
#             distances[node] = 0

#     queue = [(0, source["node_id"])]

#     while queue:
#         current_distance, current_node = heapq.heapop(queue)

#         if current_distance > distances[current_node]:
#             continue

#         for id in graph[weight]:
#             distance = current_distance + weight

def dijkstra(graph=edges, source={}):
    import heapq

    distances = {node: float("inf") for node in graph}
    distances[source] = 0

    queue = [(0, source)]

    while queue:
        current_distance, current_node = heapq.heappop(queue)

        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(queue, (distance, neighbor))
    
    return distances

