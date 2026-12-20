import rasterio
import geopandas as gpd
from pathlib import Path
from shapely.geometry import box

files = [
    "data/raw/my_dem.tif",
    "data/raw/my_landsat/LC09_L2SP_189056_20250111_20250112_02_T1_SR_B3.TIF",
    "data/raw/my_landsat/LC09_L2SP_189056_20250111_20250112_02_T1_SR_B4.TIF",
    "data/raw/my_landsat/LC09_L2SP_189056_20250111_20250112_02_T1_SR_B5.TIF",
]

study_area = gpd.read_file("data/processed/study_area_urban_UTM31.gpkg", layer="study_area")

for path in files:
    print("=" * 50)
    print(path)
    if not Path(path).exists():
        print("file not found, skipped")
        continue

    with rasterio.open(path) as src:
        print("width x height:", src.width, "x", src.height)
        print("Bands:", src.count)
        print("Data type:", src.dtypes)
        print("CRS:", src.crs)
        print("Pixel size:", src.res)
        print("Bounds:", src.bounds)
        print("nodata:", src.nodata)
        print("Transform:")
        print(src.transform)

        # extra: how much of your study area does this raster cover?
        if src.crs is None:
            print("no CRS stored in this file: coverage check skipped")
        else:
            footprint = gpd.GeoSeries([box(*src.bounds)], crs=src.crs).to_crs(study_area.crs).iloc[0]
            covered = study_area.intersection(footprint).area.sum() / study_area.area.sum() * 100
            print(f"study area covered by this raster: {covered:.1f}%")
            
            
            
            
            
            
            
            
            
            