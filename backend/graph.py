GRAPH_PATH = "data/campus_nodes_edges.json"


class Graph:
    def __init__(self):
        self.nodes = {}
        self.adjacency = {}

    def add_node(self, node: dict) -> None:
        raise NotImplementedError

    def add_edge(self, edge: dict) -> None:
        raise NotImplementedError

    def nearest_node(self, lat: float, lng: float) -> int:
        raise NotImplementedError


def load_graph(path: str = GRAPH_PATH) -> Graph:
    raise NotImplementedError
