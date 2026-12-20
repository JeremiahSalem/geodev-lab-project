import matplotlib.pyplot as plt
import rasterio
import geopandas as gpd
from rasterio.windows import Window, bounds as window_bounds
from pathlib import Path

PAD = 3000  # metres of margin around the study area in the close-up

with rasterio.open("data/processed/ndvi_benin.tif") as src:
    crs = src.crs

    # overview of the whole tile: read every 8th pixel so it draws quickly
    ndvi_tile = src.read(1, masked=True, out_shape=(src.height // 8, src.width // 8))
    tile_extent = (src.bounds.left, src.bounds.right, src.bounds.bottom, src.bounds.top)

    # your vector layers, moved into the raster's CRS (the raster itself is not touched)
    study_area = gpd.read_file("data/processed/study_area_urban_UTM31.gpkg", layer="study_area").to_crs(crs)
    waste = gpd.read_file(
        "data/processed/Waste_collection_point_urban_UTM31.gpkg",
        layer="Waste_collection_point_urban_UTM31",
    ).to_crs(crs)

    # close-up window around the study area
    minx, miny, maxx, maxy = study_area.total_bounds
    row_top, col_left = src.index(minx - PAD, maxy + PAD)
    row_bottom, col_right = src.index(maxx + PAD, miny - PAD)
    window = Window.from_slices(
        (max(row_top, 0), min(row_bottom + 1, src.height)),
        (max(col_left, 0), min(col_right + 1, src.width)),
    )
    ndvi_zoom = src.read(1, window=window, masked=True)
    left, bottom, right, top = window_bounds(window, src.transform)
    zoom_extent = (left, right, bottom, top)


def draw(data, extent, title, filename, point_size):
    fig, ax = plt.subplots(figsize=(7, 8))
    image = ax.imshow(data, cmap="RdYlGn", vmin=-0.2, vmax=0.9, extent=extent)
    study_area.boundary.plot(ax=ax, color="black", linewidth=1)
    waste.plot(ax=ax, color="black", markersize=point_size)
    ax.set_xlim(extent[0], extent[1])
    ax.set_ylim(extent[2], extent[3])
    fig.colorbar(image, ax=ax, label="NDVI", shrink=0.7)
    ax.set_title(title)
    ax.set_axis_off()
    fig.savefig(filename, dpi=150, bbox_inches="tight")
    print("saved", filename)


Path("month-03/week-12").mkdir(parents=True, exist_ok=True)
draw(ndvi_tile, tile_extent, "NDVI, whole Landsat 9 tile\n11 January 2025",
     "month-03/week-12/ndvi_tile_map.png", 4)
draw(ndvi_zoom, zoom_extent, "Vegetation index (NDVI), Benin City urban LGAs\nLandsat 9, 11 January 2025",
     "month-03/week-12/ndvi_benin_map.png", 12)