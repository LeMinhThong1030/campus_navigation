import os
import json

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_FILE = os.path.join(ROOT_DIR, "data", "data.geojson")
OUT_FILE = os.path.join(os.path.dirname(__file__), "out")

with open(file=DATA_FILE, mode="r", encoding="utf-8") as f:
    features = json.load(f).get("features", [])