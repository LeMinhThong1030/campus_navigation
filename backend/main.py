from backend import graphGeojson, weather, algorithm, OUT_FILE
import os
import json

locationsPath = os.path.join(OUT_FILE, "locations.json")
with open(locationsPath, mode="r", encoding="utf-8") as f:
    locations = json.load(f).get("locations", [])

edgesPath = os.path.join(OUT_FILE, "edges.json")
with open(edgesPath, mode="r", encoding="utf-8") as f:
    edges = json.load(f).get("edges", [])

def main():
    # graphGeojson.exportEdgesJson()
    # graphGeojson.exportLocationsJson()
    # graphGeojson.exportNodesJson()
    # weather.exportWeatherJson()

    for location in locations:
        if location.get("name") == "Entrance Side Gate 1":
            start = location
        if location.get("name") == "Lecture Hall":
            end = location
    graph = algorithm.getGraph(start)

    for node, val in graph.items():
        print(node, val)
    


if __name__ == "__main__":
    main()
