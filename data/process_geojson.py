import json

INPUT_PATH = "data/campus.geojson"
OUTPUT_PATH = "data/campus_nodes_edges.json"


def load_geojson(path: str) -> dict:
    raise NotImplementedError


def build_graph(geojson: dict) -> dict:
    raise NotImplementedError


def save_graph(graph: dict, path: str) -> None:
    raise NotImplementedError


if __name__ == "__main__":
    save_graph(build_graph(load_geojson(INPUT_PATH)), OUTPUT_PATH)
