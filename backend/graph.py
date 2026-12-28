import networkx as nwx
import matplotlib.pyplot as plt
import json
import osmnx as ox
import geopandas as gpd

GRAPH_PATH = "data/campus_nodes_edges.json"
with open(GRAPH_PATH, encoding="utf-8") as f:
    data = json.load(f)

class Graph:
    def __init__(self, data):
        self.nodes = {n["id"]: n for n in data["nodes"]}
        self.adjacents = {nid: [] for nid in self.nodes}
        for e in data["edges"]:
            self.adjacents[e["from"]].append((e["to"], e))
            self.adjacents[e["to"]].append((e["from"], e))

    def add_node(self, node: dict) -> None:
        pass

    def add_edge(self, edge: dict) -> None:
        pass

    def nearest_node(self, lat: float, lng: float) -> int:
        raise NotImplementedError


def load_graph(path: str = GRAPH_PATH) -> Graph:
    plt.show()
