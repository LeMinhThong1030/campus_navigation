261219
    Trimmed down skeleton files and libraries to only contain:
        __init__.py (header file)
        main.py
        algorithm.py for Dijkstra's Algorithm
        graphGeojson.py for graphing Edges and Point of Interests (POIs)
            Defined class Edge and Location
            Finished:
                getNodeId() to generate node id from vertex 
                getEdges() to read and return a list of edge objects
                haversine() to calculate distance between adjacent vertices for edge distance
                getLocationName() -> to get only the English name of the structure
            Working on getLocations()
        Down to two libraries: fastapi and uvicorn

    Plan to:
        -Grasping and implementing Dijkstra Algorithm
        -Finishing findCentroid(), then getLocations() 

261220
    Finished:
        polygonCentroid() to calculate the centroid of a structure.
        multiPolygonCentroid() to calculate the centroid of the largest polygon of a structure.
        getLocations() to read and return a list of location/POI objects.
        exportEdgesJson() to generate and export edges.
        exportLocationsJson() to generate and export locations.
        exportNodesJson() to generate node id along with its coordinates.
    
    Plan to:
        Implement Dijkstra's algorithm