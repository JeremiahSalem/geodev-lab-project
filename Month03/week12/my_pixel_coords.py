import rasterio
import geopandas as gpd

waste = gpd.read_file(
    "data/processed/Waste_collection_point_urban_UTM31.gpkg",
    layer="Waste_collection_point_urban_UTM31",
)

for path in ("data/processed/my_dem_UTM31.tif", "data/processed/ndvi_benin.tif"):
    print("=" * 50)
    print(path)
    with rasterio.open(path) as src:
        print("CRS:", src.crs)
        x, y = src.xy(0, 0)
        print("Centre of the top-left pixel:", round(x, 1), round(y, 1))

        # the first waste point, moved into this raster's CRS
        point = waste.to_crs(src.crs).geometry.iloc[0]
        print("First waste point in this CRS:", round(point.x, 1), round(point.y, 1))

        row, col = src.index(point.x, point.y)
        print("That location is row", row, "column is", col)

        # index() does not raise an error for a point outside the raster, so check it
        inside = 0 <= row < src.height and 0 <= col < src.width
        print("inside the raster:", inside)
        if inside:
            value = src.read(1, window=((row, row + 1), (col, col + 1)), masked=True)[0, 0]
            print("pixel value:", value)
            cx, cy = src.xy(row, col)
            print("pixel centre:", round(cx, 1), round(cy, 1))