import rasterio
from rasterio.warp import reproject
from rasterio.enums import Resampling


with rasterio.open("dem.tif") as dem:

    dst_transform = dem.transform
    dst_crs = dem.crs
    width = dem.width
    height = dem.height


with rasterio.open("satellite.tif") as src:

    profile = src.profile.copy()

    profile.update({
        "crs": dst_crs,
        "transform": dst_transform,
        "width": width,
        "height": height
    })


    with rasterio.open(
        "satellite_aligned.tif",
        "w",
        **profile
    ) as dst:

        for i in range(1,4):

            reproject(
                source=rasterio.band(src,i),
                destination=rasterio.band(dst,i),
                src_crs=src.crs,
                dst_crs=dst_crs,
                src_transform=src.transform,
                dst_transform=dst_transform,
                resampling=Resampling.bilinear
            )