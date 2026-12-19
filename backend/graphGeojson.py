from __init__ import features, DATA_FILE, OUT_FILE
from dataclasses import dataclass
import json
import math

@dataclass
class Edge:
    from_node: str
    to_node: str
    distance: float
    osm_id: str = ""
    covered: bool = False
    highway: str = ""
    surface: str = "paved"
    width: str = "3"


@dataclass
class Location:
    id: str
    name: str
    lat: float
    lon: float
    node_id: str
    osm_id: str = ""
    type: str = ""


# Calculate distance between two adjacent points
def haversine(lat1, lon1, lat2, lon2):

    # Distance betweet latitudes and longtitudes
    # Converting the distances to radian
    dLat = (lat2 - lat1) * math.pi / 180.0
    dLon = (lon2 - lon1) * math.pi /180.0

    #Converting latitudes radian
    lat1 *= math.pi / 180.0
    lat2 *= math.pi / 180.0

    # Earth's radius = 6371 (km)
    radius = 6371

    # Calculate haversine of central angle:
    a = (pow(math.sin(dLat*0.5), 2) + 
         pow(math.sin(dLon*0.5), 2) * 
         math.cos(lat1) * math.cos(lat2))
    
    # Applying the formula
    distance = 2 * radius * math.asin(math.sqrt(a))

    return distance

def getNodeId(coord: list) -> dict:
    for c in coord:
        # Get latitude and longtitude
        lon, lat = c[0], c[1] 
        # Make node id by the format "latitude,longtitude"
        # rounded to 6-decimal precisions to dectect intersection merging.
        id = f"{lat:.6f},{lon:.6f}"  
    return id

def getEdges():

    for feat in features:
        geometry = feat.get("geometry")
        properties = feat.get("properties")
        if geometry.get("type") == "LineString":
            coordinates = geometry.get("coordinates")
            index = 0
            for _ in range(len(coordinates)-1):
                edge = Edge()

                # Pass in initial element of 'coordinates' to get node_id
                edge.from_node = getNodeId(coordinates[index])

                # Extract latitude and longtitude from the inital element
                lat1, lon1 = coordinates[index][1], coordinates[index][0]

                # Get the next adjacent node_id
                index += 1
                edge.to_node = getNodeId(coordinates[index])

                # Extract the adjacent node values
                lat2, lon2 = coordinates[index][1], coordinates[index][0]

                # Calculate the distance between two nodes in the iterate.
                edge.distance = haversine(lat1, lon1, lat2, lon2)

            # Extract other basic attributes
            edge.osm_id = properties.get("@id", "unknown")
            edge.covered = properties.get("covered", False)
            edge.highway = properties.get("highway", "unknown")
            edge.surface = properties.get("surface", "unknown")
            edge.width = properties.get("width", "unknown")

def getLocationName(properties: dict) -> str:
    if properties.get("alt_name"):
        return properties.get("alt_name")
    return properties.get("name")
def getLocations():
    for feat in features:
        geometry = feat.get("geometry")
        properties = feat.get("properties")
        if not geometry.get("type") == "LineString":
            location = Location()
            location.id = properties.get("@id", "unknown")
    pass
