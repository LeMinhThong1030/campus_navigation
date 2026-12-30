import json
import os
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from backend import algorithm, OUT_FILE
from backend import graphGeojson


app = FastAPI(title="Campus Navigation API")

with open(os.path.join(OUT_FILE, "locations.json"), mode="r", encoding="utf-8") as f:
    locations = json.load(f).get("locations", [])

with open(os.path.join(OUT_FILE, "nodes.json"), mode="r", encoding="utf-8") as f:
    nodes = json.load(f).get("edges", [])

@app.get("/")
def serve_gui():
    return FileResponse("gui.html")

@app.get("/locations")
def get_locations():
    return {"locations" : locations}

@app.get("/route")
def get_route(start:str, end:str, is_raining:bool=False, rain_mm:float=0.0):
    graph = algorithm.getGraph(is_raining=is_raining, rain_mm=rain_mm)
    if start not in graph and end not in graph:
        raise HTTPException(status_code=404, detail="Not found locations.")

    node_ids, total_weight = algorithm.dijkstra(graph, start, end)
    if not node_ids:
        raise HTTPException(status_code=404, detail="No paths found.")
    coord = [nodes[id] for id in node_ids if id in nodes]

    return {
        "total_weight" : total_weight,
        "path" : node_ids,
        "coordinates" : coord
    }


def main():
    # graphGeojson.exportEdgesJson()
    # graphGeojson.exportLocationsJson()
    # graphGeojson.exportNodesJson()
    # algorithm.exportGraphJson()
    pass


if __name__ == "__main__":
    main()
