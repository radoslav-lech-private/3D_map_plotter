import requests
import osm2geojson
import json


south, north, west, east = (
    49.22697,
    49.30722,
    19.91062,
    19.99757
)


query = f"""
[out:json][timeout:60];

(
  way["highway"="path"]({south},{west},{north},{east});
  way["highway"="footway"]({south},{west},{north},{east});
  way["highway"="track"]({south},{west},{north},{east});
  relation["route"="hiking"]({south},{west},{north},{east});
);

(._;>;);

out body;
"""

url = "https://overpass.kumi.systems/api/interpreter"


headers = {
    "User-Agent": "3DMapPlotter/1.0 (Personal Python project)"
}
response = requests.post(
    "https://overpass-api.de/api/interpreter",
    data={"data": query},
    headers=headers,
    timeout=180,
)

print(response.status_code)


osm_json = response.json()

geojson = osm2geojson.json2geojson(osm_json)

with open("trails.geojson", "w", encoding="utf-8") as f:
    json.dump(
        geojson,
        f,
        indent=2
    )
