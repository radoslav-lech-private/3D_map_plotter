# 3D Map Plotter

Interactive **3D terrain models of real places**, built from open data. The project downloads a digital elevation model (DEM) and satellite imagery for any bounding box, drapes the imagery over the terrain and renders an interactive 3D scene you can rotate and zoom. The default area is **Zakopane and the Polish Tatra Mountains**.

## Pipeline

| Step | Script | What it does | Data source |
|------|--------|--------------|-------------|
| 1 | `1_get_satellite.py` | Downloads satellite tiles for the bounding box (zoom 17) and stitches them into `satellite_texture.png` | Esri World Imagery via `contextily` |
| 1.1 | `1_1_1_align_satellite.py` | *(optional)* Reprojects a GeoTIFF satellite image onto the DEM's CRS and grid (bilinear resampling), producing `satellite_aligned.tif` | — |
| 2 | `2_get_dem_file.py` | Downloads the SRTM GL1 (~30 m) elevation model as `dem.tif` | [OpenTopography Global DEM API](https://portal.opentopography.org/) |
| 3 | `3_get_trails.py` | Fetches hiking paths, footways, tracks and hiking routes and saves them as `trails.geojson` | OpenStreetMap via the Overpass API |
| 4 | `4_plot_data.py` | Builds the 3D mesh and renders it | — |

### How the 3D rendering works

- The DEM is read with `rasterio`, nodata cells are masked, and each pixel is converted to lon/lat with the raster's affine transform.
- A `pyvista.StructuredGrid` is built from (lon, lat, elevation × `Z_SCALE`). The vertical exaggeration is tunable because the horizontal axes are in degrees.
- **UV texture coordinates** are calculated from the DEM bounds, so the satellite image lines up with the terrain.
- The textured surface is shown in an interactive PyVista window.

Trail overlays are prepared: elevations are sampled from the DEM along each trail, and the lines are lifted slightly above the surface. This part is still being finished and is commented out in `4_plot_data.py`.

## Getting started

```bash
pip install rasterio numpy pyvista pillow geopandas contextily requests osm2geojson
```

1. Get a free API key from [OpenTopography](https://portal.opentopography.org/) and set it as an environment variable (it is never stored in the code):

   ```bash
   export OPENTOPOGRAPHY_API_KEY=your_key        # macOS / Linux
   set OPENTOPOGRAPHY_API_KEY=your_key           # Windows (cmd)
   ```
2. Set the bounding box (`south, north, west, east`) in scripts 1–3. Presets for Zakopane, the Five Polish Ponds Valley (Dolina Pięciu Stawów) and Kuala Lumpur are included as comments.
3. Run the scripts in order:

```bash
python 1_get_satellite.py
python 2_get_dem_file.py
python 3_get_trails.py      # optional
python 4_plot_data.py
```

## Tech stack

Python · rasterio · PyVista (VTK) · contextily · GeoPandas · Pillow · NumPy · OpenTopography API · Overpass API (OpenStreetMap)

## Roadmap

- [ ] Overlay hiking trails on the 3D terrain
- [ ] Reproject to a metric CRS (e.g. UTM) for true-scale elevation
- [ ] One shared config file for the bounding box instead of per-script constants
- [ ] Export to glTF/STL for 3D printing or web viewers

## Author

**Radosław Lech** — [GitHub](https://github.com/radoslavlech)
