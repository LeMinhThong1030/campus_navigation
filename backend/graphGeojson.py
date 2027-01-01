from backend.header import DATA_FILE, OUT_FILE
from dataclasses import dataclass, asdict
import os
import json
import math

with open(file=DATA_FILE, mode="r", encoding="utf-8") as f:
    features = json.load(f).get("features", [])
    
"""
data.geojson list coordinates in [lon, lat] format,
the functions reverse to use [lat, lon] format.
"""

@dataclass
class Edge:
    from_node: str = "0.000000"
    to_node: str = "0.000000"
    distance: float = 0.0
    osm_id: str = ""
    covered: bool = False
    highway: str = ""
    surface: str = "paved"
    width: str = "3"


@dataclass
class Location:
    name: str = "unknown"
    lat: float = 0.0
    lon: float = 0.0
    node_id: str = "0.000000,0.000000"
    osm_id: str = ""
    type: str = ""

# Tracks for similar nodes
nodes = {}
restricted_buildings = ["Central Plant", "Solar Pannel Field", "Sports Hall"]

# Calculate distance between two adjacent points
def haversine(lat1, lon1, lat2, lon2):

    # Distance between latitudes and longitudes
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

# Get the centroid coordinates of polygon type
def polygonCentroid(vertices: list) -> list:
    centroid = [0, 0] # Set centroid coordinates to the origin [0, 0]
    n = len(vertices)
    signedArea = 0.0

    # Extract vertices pairs
    for i in range(n):
        x0 = vertices[i][1]
        y0 = vertices[i][0]
        x1 = vertices[(i+1)%n][1]
        y1 = vertices[(i+1)%n][0]

        # Calculate areas going couter-clockwise and clockwise
        A = (x0 * y1) - (x1 * y0)
        triArea = A * 0.5

        # Then sums those value up to cancel out overlapped areas to get the polygon area
        signedArea += triArea

        # Calculate the centroid of each triangles, then its weighted sum 
        centroid[0] += ((x0 + x1) / 3) * triArea
        centroid[1] += ((y0 + y1) / 3) * triArea 

    avgLat, avgLon = 0, 0
    # Accounting for vertices arranged in a straight line,
    # self-intersecting polygon and merging vertices
    if abs(signedArea) < 1e-12:
        avgLat = 0
        avgLon = 0
        for vec in vertices:
            avgLat += vec[1]
            avgLon += vec[0]
        return [avgLat/n, avgLon/n]
    
    # Calculate the centroid of polygon
    centroid[0] /= signedArea
    centroid[1] /= signedArea

    return centroid

# Get the centroid coordinates from the largest polygon
def multiPolygonCentroid(polygons: list):
    maxSignedArea = -1.0
    maxPolygon = []
    for polygon in polygons:
        for poly in polygon:
            vertices = poly
            # Find polygon area:
            n = len(vertices)
            signedArea = 0.0
            for i in range(n):
                x0 = vertices[i][1]
                y0 = vertices[i][0]
                x1 = vertices[(i+1)%n][1]
                y1 = vertices[(i+1)%n][0]

                # Calculate areas going couter-clockwise and clockwise
                A = (x0 * y1) - (x1 * y0)
                triArea = A * 0.5

                # Then sums those value up to cancel out overlapped areas to get the polygon area
                signedArea += triArea

            # Find the largest polygon:
            if maxSignedArea < abs(signedArea):
                maxPolygon = vertices
                maxSignedArea = abs(signedArea)
        
    return polygonCentroid(maxPolygon) 

# Get node id from vertex
def getNodeId(coord: list) -> str:

    # Get latitude and longitude
    lat, lon = coord[1], coord[0] 
    # Make node id by the format "latitude,longitude"
    # rounded to 6-decimal precisions to dectect intersection merging.
    id = f"{lat:.6f},{lon:.6f}"  
    return id

# Connected centroid of assigned buildings to its nearest node, and update edges data
def CentroidToEdges(coord: list, refs: dict):
    lat, lon = coord[0], coord[1]
    centroid_id = getNodeId([lon, lat])
    nodes[centroid_id] = [lat, lon]

    extra_edges = []
    for node, coord in refs.items():
        dist = haversine(lat, lon, coord[0], coord[1]) * 1000
        extra_edge = Edge()
        extra_edge.from_node = centroid_id
        extra_edge.to_node = node
        extra_edge.distance = dist
        extra_edge.osm_id = "custom"
        extra_edge.covered = True
        extra_edge.highway = "footway"
        extra_edge.surface = "paved"
        extra_edge.width = "3"
        extra_edges.append(extra_edge)

    return extra_edges

# Snap location node to the nearest node
def getNearestNodeId(coord: list, refs: dict) -> str:
    id = getNodeId(coord)
    lat = coord[1]
    lon = coord[0]
    nearest_dist = float("inf")
    for node_id, c in refs.items():
        dist = haversine(lat, lon, c[0], c[1])
        if nearest_dist > dist:
            nearest_dist = dist
            id = node_id
    return id

def getData():
    edges = []
    for feat in features:
        geometry = feat.get("geometry")
        properties = feat.get("properties")
        if geometry.get("type") == "LineString":
            coordinates = geometry.get("coordinates")

            for i in range(len(coordinates)-1):

                # Get adjacent node pairs
                node = coordinates[i]
                next_node = coordinates[i+1]

                edge = Edge()
                # Get first node
                edge.from_node = getNodeId(node)
                lat1, lon1 = node[1], node[0]

                # Get the next node
                edge.to_node = getNodeId(next_node)
                lat2, lon2 = next_node[1], next_node[0]

                # Keep track of all recorded nodes to snap locations to
                if not nodes.get(edge.from_node):
                    nodes[edge.from_node] = [lat1, lon1]
                if not nodes.get(edge.to_node):
                    nodes[edge.to_node] = [lat2, lon2]

                # Calculate the distance between the adjacent nodes.
                edge.distance = haversine(lat1, lon1, lat2, lon2) * 1000

                # Extract other basic attributes
                edge.osm_id = properties.get("@id", "unknown")
                if properties.get("covered") == "no" or not properties.get("covered"):
                    edge.covered = False
                else:
                    edge.covered = True
                edge.highway = properties.get("highway", "unknown")
                edge.surface = properties.get("surface", "unknown")
                edge.width = properties.get("width", "unknown")

                # Order the objects in a list
                edges.append(edge)

    walkway_nodes = dict(nodes)
    locations = []
    for feat in features:
        geometry = feat.get("geometry")
        properties = feat.get("properties")
        if geometry.get("type") == "LineString":
            continue
        if not getLocationName(properties):
            continue

        coordinates = geometry.get("coordinates")

        # Calculate the centroid coordinates
        if geometry.get("type") == "Polygon":
            for coord in coordinates:
                centroid = polygonCentroid(coord)
        elif geometry.get("type") == "MultiPolygon":
            # Centroid of multipolygon structure will be of its largest polygon.
            centroid = multiPolygonCentroid(coordinates) 
        elif geometry.get("type") == "Point":
            centroid = [coordinates[1], coordinates[0]]

        # Initialize location object
        
        location = Location()
        location.name = getLocationName(properties)
        
        # A location can have multipolygon property by of type Polygon,
        # indicating they are a subset of a larger structure
        if properties.get("type"):
            location.type = properties["type"]
        else:
            location.type = geometry["type"]
        location.osm_id = properties.get("@id", "unknown")

        location.lat, location.lon = centroid

        if location.name in restricted_buildings:
            location.node_id = getNearestNodeId(coord=[location.lon, location.lat], refs=walkway_nodes)
        elif location.name == "Exhibition Hall":
            location.node_id = getNodeId([location.lon, location.lat])
            admin_id = "11.109910,106.615105"
            if admin_id in nodes:
                edges += CentroidToEdges(nodes[admin_id], refs=walkway_nodes)
        else:
            entry_nodes = {}
            wall_segments = getLineSegments(coordinates)
            max_dist = 23.0 # meters
            for node_id, coord in walkway_nodes.items():
                dist = perpendicularDistance(
                    point1=wall_segments[0][0], 
                    point2=wall_segments[0][1], 
                    origin=[coord[1], coord[0]])

                
                if dist <= max_dist:
                    entry_nodes[node_id] = coord
                        
                
            location.node_id = getNodeId([location.lon, location.lat])
            edges += CentroidToEdges(centroid, refs=entry_nodes)
        
        # Organize the objects in a list:
        locations.append(location)
    
    return edges, locations
        
def getLineSegments(polygons: list) -> list:
    outer_ring = []
    poly = polygons[0]
    for ring in poly:
        outer_ring.append(ring)

    segments = []
    for segment in zip(outer_ring, outer_ring[1:]):
        segments.append(segment)
    return segments

def perpendicularDistance(
        point1: list[float, float], 
        point2: list[float, float], 
        origin: list[float, float]) -> float:

    # Approximate conversion factor from degrees to meters
    meters_per_lat = 111320.0  

    # Adjust for latitude
    meters_per_lon = 111320.0 * math.cos(math.radians(origin[0]))  
    
    # lon, lat: converted to meters for distance calculation
    x1, y1 = point1[0] * meters_per_lon, point1[1] * meters_per_lat
    x2, y2 = point2[0] * meters_per_lon, point2[1] * meters_per_lat
    x0, y0 = origin[0] * meters_per_lon, origin[1] * meters_per_lat


    # The dot product between wall segments and point1 to origin, divided by the wall segments length
    # to measure how far the origin from the wall
    t = ((x2 - x1) * (x0 - x1) + (y2 - y1) * (y0 - y1)) / (((x2 - x1) + (y2 - y1)) ** 2)

    if t < 0:
        return math.sqrt(abs((x0 - x1) ** 2 - (y0 - y1) ** 2))
    elif t > 1:
        return math.sqrt(abs((x0 - x2) ** 2 - (y0 - y2) ** 2))
    else:
        # Area of parallelogram formed by point1, point2, origin : base x height
        numerator = abs((y2 - y1) * x0 - (x2 - x1) * y0 + (x2 * y1) - (y2 * x1))

        # Base = distance between point1 and point2
        denominator = math.sqrt((y2 - y1) ** 2 + (x2 - x1) ** 2)

        # Distance from origin to the line segment
        distance = numerator / denominator if denominator != 0 else 0.0
        return distance

def getLocationName(properties: dict) -> str:
    if properties.get("alt_name"):
        return properties["alt_name"]
    elif properties.get("name"):
        return properties["name"]
    else:
        return None

edges, locations = getData()
def exportEdgesJson(outPath=OUT_FILE):
    os.makedirs(outPath, exist_ok=True)
    json_edges = {"edges": []}
    json_edges["edges"] = [asdict(edge) for edge in edges]
    filePath = os.path.join(outPath, "edges.json")
    with open(filePath, "w", encoding="utf-8") as f:
        json.dump(json_edges, f, ensure_ascii=False, indent=2)

def exportLocationsJson(outPath=OUT_FILE):
    os.makedirs(outPath, exist_ok=True)
    json_locations = {"locations": []}
    json_locations["locations"] = [asdict(location) for location in locations]
    filePath = os.path.join(outPath, "locations.json")
    with open(filePath, "w", encoding="utf-8") as f:
        json.dump(json_locations, f, ensure_ascii=False, indent=2)

def exportNodesJson(outPath=OUT_FILE):
    os.makedirs(outPath, exist_ok=True)
    filePath = os.path.join(outPath, "nodes.json")
    with open(filePath, "w", encoding="utf-8") as f:
        json.dump(nodes, f, ensure_ascii=False, indent=2)


exportEdgesJson()
exportLocationsJson()
exportNodesJson()

with open(os.path.join(OUT_FILE, "edges.json"), mode="r", encoding="utf-8") as f:
    edges = json.load(f).get("edges", [])

with open(os.path.join(OUT_FILE, "locations.json"), mode="r", encoding="utf-8") as f:
    locations = json.load(f).get("locations", [])

with open(os.path.join(OUT_FILE, "nodes.json"), mode="r", encoding="utf-8") as f:
    nodes = json.load(f)