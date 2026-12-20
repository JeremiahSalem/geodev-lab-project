# Week 10: GeoPandas, layers as tables

## What this folder contains

### Guided Scripts
- [x] `csv_to_points.py`: Converts a facility CSV with longitude and latitude columns into spatial points.
- [x] `explore_layer.py`: Inspects a ward layer: first rows, shape, geometry types, CRS and bounds.
- [x] `explore_pandas.py`: Inspects a ward layer with GeoPandas (same checks).
- [x] `filter_sort.py`: Filters wards by population, ranks them and adds a population-in-thousands column.
- [ ] `join_population.py`: Joins a population table to wards by name (not completed: I have no population table for my study area yet).
- [x] `make_map.py`: Creates and exports a health facility map.
- [x] `save_outputs.py`: Exports ward data as a GeoPackage and a CSV file.
- [x] `facilities_map.png`: Health facility map of Ibadan North.

### Independent Challenge (my own data: Benin City)
- [x] `make_waste_csv.py`: Converts my waste points shapefile into a CSV with longitude and latitude columns.
- [x] `waste_csv_to_point.py`: Rebuilds the points from the CSV and saves them as a GeoPackage.
- [x] `my_explore_pandas.py`: Counts nulls per column, drops mostly empty columns and clips my layers to the three urban LGAs.
- [x] `my_explore_layers.py`: Inspects the clipped layers: rows, geometry types, CRS and bounds.
- [x] `recompute_coverage.py`: Recomputes settlement areas and the uncovered percentage after clipping.
- [x] `my_filter_sort.py`: Filters and ranks settlements by uncovered area and summarises road length.
- [x] `my_make_map.py`: Creates a map of the study area and a zoomed map of the waste points.
- [x] `waste_points_map.png` and `waste_points_zoom_map.png`: The two maps.

## How to run it
From the repository root: `uv run month-03/week-10/my_make_map.py`

## What I found
- Clipping to the three urban LGAs (Oredo, Egor, Ikpoba-Okha) cut settlements from 26,769 to 19,067 and roads from 30,228 to 22,231. All 38 waste points stayed.
- My roads layer had 130 columns and 126 of them had nulls. Only 7.3% of roads carry a surface tag and 5.7% a name, so paved and unpaved roads cannot be separated.
- 270 features in my "roads" layer had no highway tag and were rivers, a pipeline and a power line. I removed them before measuring road length.

## What went wrong and how I fixed it
- My terminal was in the wrong folder, so `uv run` could not find my files. I now check that the prompt ends in the project folder before running anything.
- Some saves failed because `data/processed` did not exist, because I wrote `layers=` instead of `layer=`, and because I typed EPSG:4236 instead of EPSG:4326. I fixed each one from the last line of the error.
- Most other errors were typos, such as `.upp()` for `.upper()`.
