from backend import graphGeojson

def main():
    graphGeojson.exportEdgesJson()
    graphGeojson.exportLocationsJson()
    graphGeojson.exportNodesJson()


if __name__ == "__main__":
    main()
