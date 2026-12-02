import contextily as ctx
from PIL import Image

#MALAYSIA
# west,south,east,north = (101.4752, 2.8939 ,101.8172, 3.2750)


#ZAKOPANE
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


# ctx.providers.OpenStreetMap.Mapnik
# ctx.providers.Esri.WorldImagery
# ctx.providers.Esri.WorldTopoMap
img, ext = ctx.bounds2img(
    west,
    south,
    east,
    north,
    source=ctx.providers.Esri.WorldImagery,
    ll=True,
    zoom = 17
)


image = Image.fromarray(img)


# Save as PNG
image.save(
    "satellite_texture.png"
)
