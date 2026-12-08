import rasterio
import geopandas as gpd
from pathlib import Path

folder = Path("data/raw/my_landsat")
scene = "LC09_L2SP_189056_20250111_20250112_02_T1"

study_area = gpd.read_file("data/processed/study_area_urban_UTM31.gpkg", layer="study_area")

for band in ("B3", "B4", "B5"):
    path = folder / f"{scene}_SR_{band}.TIF"
    print("=" * 50)
    print(path.name)

    with rasterio.open(path) as src:
        area = study_area.to_crs(src.crs)
        minx, miny, maxx, maxy = area.total_bounds
        row_top, col_left = src.index(minx, maxy)
        row_bottom, col_right = src.index(maxx, miny)
        print("study area spans columns", col_left, "to", col_right,
              "and rows", row_top, "to", row_bottom, "of", src.width, "x", src.height)

        touching, bad = 0, []
        for _, window in src.block_windows(1):
            overlaps = (
                window.col_off <= col_right
                and window.col_off + window.width > col_left
                and window.row_off <= row_bottom
                and window.row_off + window.height > row_top
            )
            if not overlaps:
                continue
            touching += 1
            try:
                src.read(1, window=window)
            except Exception:
                bad.append(window)

    print("blocks touching the study area:", touching, "| unreadable:", len(bad))
    for w in bad[:5]:
        print("  unreadable block at column", w.col_off, "row", w.row_off)