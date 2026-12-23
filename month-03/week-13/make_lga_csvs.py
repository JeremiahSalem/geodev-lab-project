import geopandas as gpd
from pathlib import Path

OUT = Path("data/processed/my_lga_csv")
OUT.mkdir(parents=True, exist_ok=True)

lga_all = gpd.read_file("data/raw/Edo_state_LGAs.shp").to_crs(epsg=32631)
lga_all.columns = lga_all.columns.str.strip()
lgas = lga_all[lga_all["lganame"].isin(["Oredo", "Egor", "Ikpoba-Okha"])][["lganame", "geometry"]]

waste = gpd.read_file(
    "data/processed/Waste_collection_point_urban_UTM31.gpkg",
    layer="Waste_collection_point_urban_UTM31",
)
assigned = gpd.sjoin(waste, lgas, how="left", predicate="within").drop(columns="index_right")
print(assigned["lganame"].value_counts(dropna=False))

lonlat = assigned.to_crs(4326)
assigned["longitude"] = lonlat.geometry.x
assigned["latitude"] = lonlat.geometry.y

for lga, group in assigned.dropna(subset=["lganame"]).groupby("lganame"):
    table = group.drop(columns=["geometry", "lganame"])
    path = OUT / f"{lga}.csv"
    table.to_csv(path, index=False)
    print("wrote", path, "|", len(table), "points")