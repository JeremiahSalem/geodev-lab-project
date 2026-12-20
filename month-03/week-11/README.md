# Week 11: Coordinate Reference System and Spatial Operations in Code

## What this folder contains

### Guided Scripts
- [x] `spatial_ops.py`: Creates 2 km buffers and counts facilities per ward.
- [x] `coverage_gap.py`: Calculates uncovered ward areas using 2 km buffers.
- [x] `nearest.py`: Calculates distances from ward centroids to the nearest facilities.
- [x] `clip_dissolve.py`: Clips roads to a single ward.
- [x] `fix_geometry.py`: Shows an invalid (bowtie) geometry and repairs it.
- [x] `area_wrong_and_right.py`: Reprojects wards and calculates accurate areas.
- [x] `one_point.py`: Transforms coordinates from WGS 84 to UTM Zone 31N.
- [x] `set_vs_to.py`: Demonstrates the difference between assigning and reprojecting a CRS.

### Independent Challenge (my own data: Benin City)
- [x] `my_crs.py`: Prints each layer's CRS, reprojects the three urban LGAs to UTM Zone 31N (EPSG:32631) and calculates areas.
- [x] `my_count.py`: Counts waste collection points per LGA (Oredo 34, Egor 4, Ikpoba-Okha 0).
- [x] `my_reach.py`: Calculates uncovered LGA and settlement areas using 2 km buffers.
- [x] `my_validity.py`: Checks the geometries of all my layers for invalid shapes (none found).
- [x] `my_uncovered_map.py`: Saves the uncovered settlement areas as a layer and maps them in red.

## Reason for using a 1 km buffer
1 km is the outer limit of the accessibility bands I use in this project (0-500 m, 500 m, 1000 m). It is my own threshold, not an official standard, and it measures straight-line distance, not actual travel distance.

## How to run it
From the repository root: `uv run month-03/week-11/my_reach.py`

## What I found
- 38 OSM waste points in the study area: Oredo 34, Egor 4, Ikpoba-Okha 0.
- 97% of the three LGAs lies beyond 1 km of a point. Measured on settlement area only, it is 92.5% (Oredo 76.36%, Egor 94.57%, Ikpoba-Okha 99.25%).
- No invalid geometries in settlements, study area, roads or waste points.
- Reprojecting from EPSG:4326 to EPSG:32631 matched the published area of Edo State to within about 0.2%.

## Limitation
The analysis rests on 38 OpenStreetMap points inside a box of about 5.3 km by 6.9 km, and some of them are mapped as illegal dumps. Ikpoba-Okha is about 70% of the study area and has no mapped point, so its zero more likely reflects unmapped points than missing service.

## What went wrong and how I fixed it
- Most errors were typos: `gemometry` for `geometry`, `neares` for `nearest`, `x` or a full stop where `=` or a comma belonged, a comma inside quotes, and `polygon` for `Polygon`. I fixed each one by reading the last line of the error and the caret under it.
- Scripts read `data/...` paths, so they only run from the repository root.
- My data had no `wards.gpkg` or `facilities.gpkg`, so I used my LGA and waste point layers instead.