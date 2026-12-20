import geopandas as gpd
import rasterio

with rasterio.open("data/raw/my_dem.tif") as src:
    waste = gpd.read_file(
        "data/processed/Waste_collection_point_urban_UTM31.gpkg",
        layer="Waste_collection_point_urban_UTM31",
    ).to_crs(src.crs)
    coords = [(p.x, p.y) for p in waste.geometry]
    waste["elevation_m"] = [values[0] for values in src.sample(coords)]
    nodata = src.nodata

# a point outside the DEM, or on a nodata pixel, comes back as the nodata value
waste["elevation_m"] = waste["elevation_m"].where(waste["elevation_m"] != nodata)

print(waste[["id", "name", "elevation_m"]].head())
print("points sampled:", len(waste), "| with no elevation:", waste["elevation_m"].isna().sum())
print(waste["elevation_m"].describe().round(1))