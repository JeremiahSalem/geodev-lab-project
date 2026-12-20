import rasterio
import geopandas as gpd
from pathlib import Path

folder = Path("data/raw/my_landsat")
study_area = gpd.read_file("data/processed/study_area_urban_UTM31.gpkg", layer="study_area")

for band in ("B3", "B4", "B5"):
    matches = sorted(folder.glob(f"*_SR_{band}.TIF"))
    print("=" * 50)
    if len(matches) != 1:
        print(f"{band}: expected 1 file, found {len(matches)}:", [m.name for m in matches])
        continue

    path = matches[0]
    print(path.name, "|", round(path.stat().st_size / 1024 / 1024, 1), "MB")

    with rasterio.open(path) as src:
        area = study_area.to_crs(src.crs)
        minx, miny, maxx, maxy = area.total_bounds
        row_top, col_left = src.index(minx, maxy)
        row_bottom, col_right = src.index(maxx, miny)
        print("CRS:", src.crs, "| size:", src.width, "x", src.height)

        total = touching = bad_all = bad_area = 0
        for _, w in src.block_windows(1):
            total += 1
            overlaps = (
                w.col_off <= col_right
                and w.col_off + w.width > col_left
                and w.row_off <= row_bottom
                and w.row_off + w.height > row_top
            )
            if overlaps:
                touching += 1
            try:
                src.read(1, window=w)
            except Exception:
                bad_all += 1
                if overlaps:
                    bad_area += 1

    print("blocks checked:", total, "| unreadable:", bad_all)
    print("blocks touching the study area:", touching, "| unreadable there:", bad_area)