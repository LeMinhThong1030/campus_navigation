# EXPECTED INPUT: data.geojson
# EXPECTED OUTPUT: graph of the campus involcing edges and nodes, with weights

import json
import geojson
import math
from math import radians, cos, sin, asin, sqrt
import requests
import haversine as hs
import networkx as nwx

url = f"https://api.open-meteo.com/v1/forecast?latitude={LAT}&longitude={LON}&current_weather=true"
response = requests.get(url)
data = response.json()


def haversine(lon1, lat1, lon2, lat2):
    """
    Calculate the great circle distance in kilometers between two points
    on the earth (specified in decimal degrees)
    """
    # convert decimal degrees to radians
    lon1, lat1, lon2, lat2 = map(radians, [lon1, lat1, lon2, lat2])

    # haversine formula
    dlon = lon2 - lon1
    dlat = lat2 - lat1
    a = sin(dlat / 2) ** 2 + cos(lat1) * cos(lat2) * sin(dlon / 2) ** 2
    c = 2 * asin(sqrt(a))
    r = 6371000  # Radius of earth in meters. Use 3956 for miles. Determines return value units.
    return c * r


# Load geojson data
with open("data/dat.geojson", "r") as f:
    data = json.load(f)

node = {}
edge = []
node_id_counter = 1

campus_data = {
    'nodes': list[](nodes.values()),
    'edges': edges
}

with open('campus_end_graph.json', 'w') as f:
    json.dump(campus_data, f, indent=2)

print("Complete data extraction and conversion process.")