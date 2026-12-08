import numpy as np
import geopandas as gpd
import rasterio
from rasterio.mask import mask
from pathlib import Path

jobs = {
    "data/processed/my_dem_UTM31.tif": "data/processed/dem_benin_urban_UTM31.tif",
    "data/processed/ndvi_benin.tif": "data/processed/ndvi_benin_urban_UTM32.tif",
}

study = gpd.read_file("data/processed/study_area_urban_UTM31.gpkg", layer="study_area")
study_area = study.dissolve()  # already one polygon; kept from the tutor's script

for in_path, out_path in jobs.items():
    print("=" * 50)
    print(in_path)
    if not Path(in_path).exists():
        print("file not found, skipped")
        continue

    with rasterio.open(in_path) as src:
        area = study_area.to_crs(src.crs)  # the polygon moves into the raster's CRS
        clipped, clipped_transform = mask(src, area.geometry, crop=True)
        profile = src.profile
        nodata = src.nodata
        print("CRS:", src.crs, "| nodata:", nodata)
        print("Before clip:", src.width, "x", src.height, "pixels")
        expected = area.area.sum() / (src.res[0] * src.res[1])

    for key in ("tiled", "blockxsize", "blockysize"):
        profile.pop(key, None)
    profile.update(
        height=clipped.shape[1], width=clipped.shape[2],
        transform=clipped_transform, compress="deflate",
    )
    with rasterio.open(out_path, "w", **profile) as dst:
        dst.write(clipped)

    print("After clip:", clipped.shape[2], "x", clipped.shape[1], "pixels")

    data = np.ma.masked_equal(clipped[0], nodata)
    print("pixels expected inside the outline: about", int(expected))
    print("valid pixels:", int(data.count()), f"({data.count() / expected * 100:.1f}% of expected)")
    print("min / max / mean:", round(float(data.min()), 3), "/", round(float(data.max()), 3), "/", round(float(data.mean()), 3))
    print("saved", out_path)