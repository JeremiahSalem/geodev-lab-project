import rasterio
from rasterio.warp import calculate_default_transform, reproject, Resampling
from pathlib import Path

TARGET_CRS = "EPSG:32631"
RES = 30  # metres

src_path = "data/raw/my_dem.tif"
out_path = "data/processed/my_dem_UTM31.tif"

Path("data/processed").mkdir(parents=True, exist_ok=True)

with rasterio.open(src_path) as src:
    print("before:", src.crs, "| pixel size", src.res, "| size", src.width, "x", src.height)
    before = src.read(1, masked=True)
    print("before min / max:", before.min(), "/", before.max())
    del before

    transform, width, height = calculate_default_transform(
        src.crs, TARGET_CRS, src.width, src.height, *src.bounds, resolution=RES
    )
    profile = src.profile.copy()
    profile.update(crs=TARGET_CRS, transform=transform, width=width, height=height, compress="deflate")

    with rasterio.open(out_path, "w", **profile) as dst:
        reproject(
            source=rasterio.band(src, 1),
            destination=rasterio.band(dst, 1),
            src_transform=src.transform,
            src_crs=src.crs,
            src_nodata=src.nodata,
            dst_transform=transform,
            dst_crs=TARGET_CRS,
            dst_nodata=src.nodata,
            resampling=Resampling.bilinear,
        )

with rasterio.open(out_path) as check:
    after = check.read(1, masked=True)
    print("after: ", check.crs, "| pixel size", check.res, "| size", check.width, "x", check.height)
    print("after min / max: ", after.min(), "/", after.max())
    print("valid pixels:", round(float(1 - after.mask.mean()) * 100, 1), "%")
    print("file size:", round(Path(out_path).stat().st_size / 1024 / 1024, 1), "MB")
print("saved", out_path)