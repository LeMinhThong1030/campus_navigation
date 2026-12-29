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
    ("relation", 15055960): 1.3,   # Academic Cluster 1
    ("relation", 15055963): 1.3,   # Academic Cluster 2
    ("relation", 15055964): 1.3,   # Academic Cluster 3
    ("relation", 15055961): 1.3,   # Academic Cluster 4
    ("relation", 15055962): 1.3,   # Academic Cluster 5
    ("relation", 16122624): 1.3,   # Lecture Hall

    ("way", 1281066552): 1.3,      # Library
    ("way", 1125375394): 1.2,      # Cafeteria (open plan)
    ("way", 1313950350): 1.0,      # triangle roof, unnamed (548 m²)
    # ("way", 1313950351): 1.0,      # bus stop, unnamed (96 m²)
    ("relation", 15055965): 1.3,   # Dorm 1 (open 24/7)
    ("relation", 15055966): 1.3,   # Dorm 2 (open 24/7)
    ("way", 1281066551): 1.5,    # Ceremony Hall

    # Check on site whether these are open during the day:
    # ("way", 1191706081): 1.3,    # Sports Hall
    # ("way", 1125375388): 1.3,    # Exhibition Hall
}

DOORS = {
    ("relation", 15055959): [12093474301],   # Admin: bridge entrance (floor 1) only
}

# LAT = 52.52
# LON = 13.40
# url = f"https://api.open-meteo.com/v1/forecast?latitude={LAT}&longitude={LON}&current_weather=true"
# # response = requests.get(url)
# # data = response.json()

# # Load geojson data
# with open("data/data.geojson", "r") as f:
#     data = json.load(f)


ox.settings.useful_tags_way = ox.settings.useful_tags_way + ["covered"]
G = ox.graph_from_place(
    "Vietnamese-German University", network_type="walk", retain_all=True
)
nodes, edges = ox.graph_to_gdfs(G)

#here lies the buildings
buildings = ox.features_from_place(
    "Vietnamese-German University", tags={"building": True}
)
building= buildings[
    buildings.geometry.geom_type.isin(["Polygon", "Multipolygon"])
].copy()
hubs = buildings.loc[list(WALKABLE)] # can walk through buildings

#match buildings to graph nodes
points=buildings.geometry.representative_point()
buildings["nearest_node"] = ox.distance.nearest_nodes(
    G,
    X=points.x,
    Y=points.y
)
# Select one building and align it with the graph's coordinates
building = buildings.iloc[[0]].to_crs(G.graph["crs"])


# Show the graph node used as the routing destination
node_id = building["nearest_node"].iloc[0]
node = G.nodes[node_id]

# convert to undirected
U = ox.convert.to_undirected(G)
parts = sorted(nwx.connected_components(U), key=len, reverse=True)
main, others = parts[0], parts[1:]

# for comp in others:
#     for n in comp:
#         near = min(
#             main,
#             key=lambda m: ox.distance.great_circle(
#                 G.nodes[n]["y"], G.nodes[n]["x"], G.nodes[m]["y"], G.nodes[m]["x"]
#             ),
#         )
#         dist = ox.distance.great_circle(
#             G.nodes[n]["y"], G.nodes[n]["x"], G.nodes[near]["y"], G.nodes[near]["x"]
#         )
#         if dist < 40:  # only connect if really close
#             for a, b in ((n, near), (near, n)):
#                 G.add_edge(a, b, osmid=-1, length=dist, covered="yes", highway="indoor")

# plotting

# default status for cover is no
for u, v, k, data in G.edges(keys=True, data=True):
    data.setdefault("covered", "no")

# distinguish coverity by colour
edge_colors = [
    "green" if data.get("covered") == "yes" else "grey"
    for u, v, k, data in G.edges(keys=True, data=True)
]

#plot_graph returns matplotlib fig and ax so we can overlay buildings polygon
fig , ax = ox.plot_graph(
    G,
    node_size=10,
    edge_linewidth=2,
    bgcolor="white",
    node_color="red",
    edge_color=edge_colors,
    show = False,
    close= False
)


# Show a representative point inside the building
point = building.geometry.representative_point().iloc[0]
ax.scatter(
    point.x, point.y,
    color="purple", s=50, zorder=5,
    label="Building representative point",
)

# Highlight the selected building
building.plot(
    ax=ax, facecolor="orange", edgecolor="black", zorder=3
)

ax.scatter(
    node["x"], node["y"],
    color="blue", marker="*", s=140, zorder=6,
    label="Routing destination",
)

buildings.plot(
    ax=ax,
    facecolor="lightblue",
    edgecolor=edge_colors,
    linewidth=0.5,
    alpha=0.6,
    zorder=0,
)

ax.plot(
    [point.x, node["x"]],
    [point.y, node["y"]],
    color="black", linestyle="--", linewidth=1,
    zorder=4,
)

ax.legend()
plt.show()

def is_covered(d):
    c = d.get("covered")
    return c == "yes" if not isinstance(c, list) else all(x == "yes" for x in c)
    # all() counts a merged edge as covered only if every part is


# with open('campus_end_graph.json', 'w') as f:
#     json.dump(campus_data, f, indent=2)

edges = ox.graph_to_gdfs(G, nodes=False)
print(edges["covered"].value_counts(dropna=False))
