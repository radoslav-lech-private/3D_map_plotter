import rasterio
import numpy as np
import pyvista as pv
from PIL import Image
import geopandas as gpd

Z_SCALE = 0.00002

# -------------------------
# Load DEM
# -------------------------
dem_src = rasterio.open("dem.tif")

# Read array for plotting
dem = dem_src.read(1).astype(float)
bounds = dem_src.bounds
transform = dem_src.transform

if dem_src.nodata is not None:
    dem[dem == dem_src.nodata] = np.nan

rows, cols = dem.shape

# pixel coordinates
col, row = np.meshgrid(
    np.arange(cols),
    np.arange(rows)
)

# convert pixels to lon/lat
x, y = rasterio.transform.xy(
    transform,
    row,
    col,
    offset="center"
)

x = np.array(x).reshape(dem.shape)
y = np.array(y).reshape(dem.shape)

z = np.nan_to_num(dem)
print(x.shape,y.shape,z.shape)


# -------------------------
# Create terrain
# -------------------------
grid = pv.StructuredGrid(
    x,
    y,
    z*Z_SCALE
)

terrain = grid.extract_surface()


# -------------------------
# Satellite texture
# -------------------------
img = Image.open("satellite_texture.png").convert("RGB")
texture = pv.Texture(np.array(img))


# -------------------------
# UV mapping using DEM bounds
# -------------------------
u = (
    (terrain.points[:,0] - bounds.left)
    /
    (bounds.right - bounds.left)
)

v = (
    (terrain.points[:,1] - bounds.bottom)
    /
    (bounds.top - bounds.bottom)
)

terrain.active_texture_coordinates = np.column_stack(
    (u, v)
)


# trails = gpd.read_file("trails.geojson")
# trails = trails.to_crs("EPSG:4326")
# for geom in trails.geometry:
#     if geom.geom_type == "LineString":

#         coords = list(geom.coords)

# # Rasterio expects (x, y)


# elevations = [
#     val[0]
#     for val in dem_src.sample(coords)
# ]
# trail_points = np.column_stack([
#     [c[0] for c in coords],
#     [c[1] for c in coords],
#     elevations
# ])

# trail_points[:,2] += 5

# trails_line = pv.lines_from_points(trail_points)


# print(trails_line.points.min(axis=0))
# print(trails_line.points.max(axis=0))

# -------------------------
# Plot
# -------------------------
plotter = pv.Plotter()

plotter.add_mesh(
    terrain,
    texture=texture
)

# plotter.add_mesh(
#     trails_line,
#     color="red",
#     line_width=5
# )

plotter.show()