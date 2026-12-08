import geopandas as gpd
import numpy as np
import rasterio
from rasterio.mask import mask

lga_all = gpd.read_file("data/raw/Edo_state_LGAs.shp")
lga_all.columns = lga_all.columns.str.strip()
lgas = lga_all[lga_all["lganame"].isin(["Oredo", "Egor", "Ikpoba-Okha"])][
    ["lganame", "geometry"]
].reset_index(drop=True)

# name -> (raster, decimals to round to, mean from the earlier clip, used as a check)
rasters = {
    "elevation_m": ("data/processed/my_dem_UTM31.tif", 1, 43.567),
    "ndvi": ("data/processed/ndvi_benin.tif", 3, 0.495),
}

result = lgas[["lganame"]].copy()

for name, (path, digits, earlier_mean) in rasters.items():
    means, mins, maxs, counts = [], [], [], []
    with rasterio.open(path) as src:
        zones = lgas.to_crs(src.crs)  # the polygons move into the raster's CRS
        for geom in zones.geometry:
            cells, _ = mask(src, [geom], crop=True, filled=False)
            means.append(float(cells.mean()))
            mins.append(float(cells.min()))
            maxs.append(float(cells.max()))
            counts.append(int(cells.count()))

    result[f"mean_{name}"] = np.round(means, digits)
    result[f"min_{name}"] = np.round(mins, digits)
    result[f"max_{name}"] = np.round(maxs, digits)
    result[f"pixels_{name}"] = counts

    weighted = np.average(means, weights=counts)
    print(f"{name}: pixel-weighted mean of the three LGAs = {weighted:.3f} | earlier clip gave {earlier_mean}")

print()
print(result.to_string(index=False))

result.to_csv("data/processed/lga_zonal_stats.csv", index=False)
print("saved data/processed/lga_zonal_stats.csv")