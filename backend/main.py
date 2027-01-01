from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from backend.graphGeojson import locations, nodes
from backend import algorithm

app = FastAPI(title="Campus Navigation API")


@app.get("/")
def serve_gui():
    return FileResponse("gui.html")

@app.get("/locations")
def get_locations():
    return {"locations" : locations}

@app.get("/route")
def get_route(start:str, end:str, is_raining:bool=False, rain_mm:float=0.0):
    graph = algorithm.getGraph(is_raining=is_raining, rain_mm=rain_mm)
    if start not in graph or end not in graph:
        raise HTTPException(status_code=404, detail="Not found locations.")

    node_ids, m_dist, eta = algorithm.dijkstra(graph, start, end)
    if not node_ids:
        raise HTTPException(status_code=404, detail="No paths found.")
    coord = [nodes[id] for id in node_ids if id in nodes]

    return {
        "distance" : m_dist,
        "path" : node_ids,
        "coordinates" : coord,
        "node_count" : len(node_ids),
        "eta" : eta
    }
