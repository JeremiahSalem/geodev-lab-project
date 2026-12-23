"""Convert every waste point CSV in a folder into a GeoPackage of points, and log each run.

Run from the repository root:
    uv run month-03/week-13/my_batch.py
"""
import logging
import time
from pathlib import Path

import geopandas as gpd
import pandas as pd

# Settings (constants)
INPUT_FOLDER = Path("data/processed/my_lga_csv")
OUTPUT_FOLDER = Path("data/processed/my_lga_points")
SUMMARY_FILE = Path("month-03/week-13/my_batch_summary.csv")
LOG_FILE = Path("month-03/week-13/my_batch_run.log")
WORKING_CRS = "EPSG:32631"
OVERWRITE = False
# rough box around Edo State (west, south, east, north), used to catch wrong coordinates
EDO_BOX = (4.9, 5.6, 6.8, 7.7)

# Logging
LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[logging.FileHandler(LOG_FILE), logging.StreamHandler()],
)
logging.getLogger("pyogrio").setLevel(logging.WARNING)


def csv_to_points(csv_path):
    table = pd.read_csv(csv_path)
    if table.empty:
        raise ValueError("file has no rows")
    table = table.rename(columns={"lat": "latitude", "lon": "longitude", "facility": "name"})
    missing = {"latitude", "longitude"} - set(table.columns)
    if missing:
        raise ValueError(f"missing columns: {sorted(missing)}")

    for col in ("latitude", "longitude"):
        table[col] = pd.to_numeric(table[col], errors="coerce")
    before = len(table)
    table = table.dropna(subset=["latitude", "longitude"])
    if len(table) < before:
        logging.warning("%s: dropped %d rows with empty or non-numeric coordinates",
                        csv_path.name, before - len(table))
    if table.empty:
        raise ValueError("no rows with usable coordinates")

    west, south, east, north = EDO_BOX
    inside = table["longitude"].between(west, east) & table["latitude"].between(south, north)
    if not inside.all():
        raise ValueError(
            f"{int((~inside).sum())} point(s) outside the Edo State box: "
            "check for swapped coordinates or a wrong location"
        )

    points = gpd.GeoDataFrame(
        table,
        geometry=gpd.points_from_xy(table["longitude"], table["latitude"]),
        crs="EPSG:4326",
    )
    return points.to_crs(WORKING_CRS)


def process_one(csv_path):
    out_path = OUTPUT_FOLDER / f"{csv_path.stem}.gpkg"
    if out_path.exists() and not OVERWRITE:
        logging.info("skipping %s: output already exists", csv_path.name)
        return {"file": csv_path.name, "status": "skipped", "points": None,
                "message": "output already exists"}
    points = csv_to_points(csv_path)
    points.to_file(out_path, layer="waste_points", driver="GPKG")
    logging.info("converted %s: %d points", csv_path.name, len(points))
    return {"file": csv_path.name, "status": "done", "points": len(points), "message": ""}


def main():
    start = time.perf_counter()
    logging.info("=== run started: %s -> %s ===", INPUT_FOLDER, OUTPUT_FOLDER)
    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

    results = []
    for csv_path in sorted(INPUT_FOLDER.glob("*.csv")):
        try:
            results.append(process_one(csv_path))
        except Exception as error:
            logging.error("failed on %s: %s", csv_path.name, error)
            results.append({"file": csv_path.name, "status": "failed", "points": None,
                            "message": str(error)})

    if not results:
        logging.warning("no CSV files found in %s", INPUT_FOLDER)
        return

    summary = pd.DataFrame(results)
    summary["points"] = summary["points"].astype("Int64")
    summary.to_csv(SUMMARY_FILE, index=False)

    counts = summary["status"].value_counts()
    elapsed = time.perf_counter() - start
    logging.info(
        "Finished %d files in %.1f seconds | done: %d | skipped: %d | failed: %d",
        len(results), elapsed, counts.get("done", 0), counts.get("skipped", 0), counts.get("failed", 0),
    )
    print(summary)


if __name__ == "__main__":
    main()