import os
import sys
import requests

# Set your key first, e.g.  set OPENTOPOGRAPHY_API_KEY=...  (Windows)
#                         export OPENTOPOGRAPHY_API_KEY=... (macOS/Linux)
API_KEY = os.environ.get("OPENTOPOGRAPHY_API_KEY")
if not API_KEY:
    sys.exit("Missing OPENTOPOGRAPHY_API_KEY environment variable.")

#MALAYSIA
# west,south,east,north = (101.4752, 2.8939 ,101.8172, 3.2750)

# ZAKOPANE
south, north, west, east = (
    49.22697,
    49.30722,
    19.91062,
    19.99757
)


# #5 STAWÓW
# south, north, west, east = (
#     49.21905,
#     49.30722,
#     20.01692,
#     20.06104
# )

url = "https://portal.opentopography.org/API/globaldem"

params = {
    "demtype": "SRTMGL1",
    "south": south,
    "north": north,
    "west": west,
    "east": east,
    "outputFormat": "GTiff",
    "API_Key": API_KEY
}

response = requests.get(url, params=params)

if response.status_code == 200:
    with open("dem.tif", "wb") as f:
        f.write(response.content)

    print("DEM downloaded successfully")
else:
    print(response.text)