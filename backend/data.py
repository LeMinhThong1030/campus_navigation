# EXPECTED INPUT: data.geojson
# EXPECTED OUTPUT: graph of the campus involcing edges and nodes, with weights

import json
import math
from collections import Counter
from math import asin, cos, radians, sin, sqrt

import geojson
import geopandas as gpd
import haversine as hs
import matplotlib.pyplot as plt
import momepy
import networkx as nwx
import osmnx as ox
import requests
from networkx.classes.multidigraph import MultiDiGraph

# (element type, OSM id): detour factor
WALKABLE = {
    ("relation", 15055960): 1.05,  # Academic Cluster 1
    ("relation", 15055963): 1.05,  # Academic Cluster 2
    ("relation", 15055964): 1.05,  # Academic Cluster 3
    ("relation", 15055961): 1.05,  # Academic Cluster 4
    ("relation", 15055962): 1.05,  # Academic Cluster 5
    ("relation", 16122624): 1.05,  # Lecture Hall
    ("relation", 15055965): 1.05,  # Dorm 1
    ("relation", 15055966): 1.05,  # Dorm 2
    ("way", 1281066552): 1.05,  # Library
    ("way", 1125375394): 1.05,  # Cafeteria
    # ("way", 1313950351):    1.0,   # triangle roof
    ("way", 1281066551): 1.5,  # Ceremony Hall: around, not through
    ("relation", 15055959): 1.3,  # Admin (closed, see DOORS)
}

DOORS = {
    ("relation", 15055959): [12093474301],  # Admin: bridge entrance (floor 1) only
}

# LAT = 52.52
# LON = 13.40
# url = f"https://api.open-meteo.com/v1/forecast?latitude={LAT}&longitude={LON}&current_weather=true"
# # response = requests.get(url)
# # data = response.json()

ox.settings.useful_tags_way = ox.settings.useful_tags_way + ["covered"]
G = ox.graph_from_place(
    "Vietnamese-German University", network_type="walk", retain_all=True
)

# G project
G_proj = ox.project_graph(G)
crs = G_proj.graph["crs"]
nodes, edges = ox.graph_to_gdfs(G_proj)

# here lies the buildings
buildings = ox.features_from_place(
    "Vietnamese-German University",
    tags={
        "building": True,
    },
)

pitches = ox.features_from_place(
    "Vietnamese-German University",
    tags={
        "leisure": "pitch",
    },
)

platforms = ox.features_from_place(
    "Vietnamese-German University",
    tags={
        "public_transport": "platform",
    },
)

amenities= ox.features_from_place(
    "Vietnamese-German University",
    tags= {
        "amenity": "atm",
    },
)
gates= ox.features_from_place(
    "Vietnamese-German University",
    tags= {
        "barrier": "gate",
    },
)
plant= ox.features_from_place(
    "Vietnamese-German University",
    tags= {
        "power": "plant",
    },
)

# Classify buildings
CLOSED = {("relation", 15055959), ("way", 1191706082)}

OPEN = {
    ("relation", 15055960),
    ("relation", 15055963),
    ("relation", 15055964),
    ("relation", 15055961),
    ("relation", 15055962),
    ("relation", 16122624),
    (""),
}

building = buildings[
    buildings.geometry.geom_type.isin(["Polygon", "Multipolygon"])
].copy()
hubs = buildings.loc[list(WALKABLE)]  # can walk through buildings
# match buildings to graph nodes
points = buildings.geometry.representative_point()
buildings["nearest_node"] = ox.distance.nearest_nodes(G, X=points.x, Y=points.y)

# Select one building and align it with the graph's coordinates
building = buildings.iloc[[0]].to_crs(G.graph["crs"])
#remmeber to switch to the same crs
buildings = buildings.to_crs(crs)
pitches = pitches.to_crs(crs)
platforms= platforms.to_crs(crs)
amenities=amenities.to_crs(crs)
gates=gates.to_crs(crs)
plant=plant.to_crs(crs)
# avoid missing id
missing = [k for k in WALKABLE if k not in buildings.index]
if missing:
    print("not buildings in OSM anymore:", missing)

# Show the graph node used as the routing destination
node_id = building["nearest_node"].iloc[0]
node = G.nodes[node_id]

# convert to undirected
U = ox.convert.to_undirected(G)
parts = sorted(nwx.connected_components(U), key=len, reverse=True)

# plotting


def is_covered(d):
    c = d.get("covered")
    return c == "yes" if not isinstance(c, list) else all(x == "yes" for x in c)
    # all() counts a merged edge as covered only if every part is


edges = ox.graph_to_gdfs(G, nodes=False)
print(edges["covered"].value_counts(dropna=False))
