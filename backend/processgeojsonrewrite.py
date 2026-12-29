# EXPECTED INPUT: data.geojson
# EXPECTED OUTPUT: graph of the campus involcing edges and nodes, with weights

import json
import math
from math import asin, cos, radians, sin, sqrt

import geojson
import geopandas as gpd
import haversine as hs
import matplotlib as plt
import momepy
import networkx as nwx
import osmnx as ox
import requests

# LAT = 52.52
# LON = 13.40
# url = f"https://api.open-meteo.com/v1/forecast?latitude={LAT}&longitude={LON}&current_weather=true"
# # response = requests.get(url)
# # data = response.json()

# # Load geojson data
# with open("data/data.geojson", "r") as f:
#     data = json.load(f)

# node = {}
# edge = []
# node_id_counter = 1

# buildings = gpd.read_file(momepy.datasets.get_path("bubenec"), layer = "buildings")
# ax = buildings.plot(figsize=(8,8))
# ax.set_axis_off()

G = ox.graph_from_place("Vietnamese-German University", network_type="walk")
nodes, edges = ox.graph_to_gdfs(G)
ox.plot_graph(
    G,
    node_size=10,
    edge_linewidth=1,
    bgcolor="white",
    node_color="red",
    edge_color="gray",
)

# with open('campus_end_graph.json', 'w') as f:
#     json.dump(campus_data, f, indent=2)

print("Complete data extraction and conversion process.")
