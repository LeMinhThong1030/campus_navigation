from backend.graph import Graph


def dijkstra(graph: Graph, start: int, end: int, accessible_only: bool = False, edge_cost=None) -> list[int]:
    raise NotImplementedError


def alternative_routes(graph: Graph, start: int, end: int, count: int = 2) -> list[list[int]]:
    raise NotImplementedError
