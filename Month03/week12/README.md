# Week 12: Rasters in Python with rasterio

## What this folder contains

### Guided Scripts
- [x] `inspect_raster.py`: Prints a raster's size, bands, data type, CRS, pixel size, bounds and nodata value.
- [x] `ndvi.py`: Computes NDVI from the Landsat red and near-infrared bands.
- [x] `plot_raster.py`: Plots the NDVI raster as a map.
- [x] `clip_raster.py`: Clips a raster to the study area.
- [x] `reproject_raster.py`: Reprojects a raster to a new CRS.
- [x] `pixel_coords.py`: Converts between pixel rows and columns and map coordinates.
- [x] `read_values.py`: [one line: what this script does]
- [x] `sample_points.py`: Reads raster values at point locations.
- [x] `zonal_stats.py`: Calculates the mean raster value inside each polygon.
- [x] `ndvi_map.png`: NDVI map from the starter data.

### Independent Challenge (my own data: Benin City)
- [x] `check_landsat.py` and `check_study_area_block.py`: Check every Landsat band for damaged blocks, and check only the blocks over my study area.
- [x] `my_inspect_raster.py`: Inspects my DEM and a Landsat band and checks how much of my study area they cover.
- [x] `my_reproject_raster.py`: Reprojects my DEM from EPSG:4326 to EPSG:32631 at 30 m.
- [x] `my_ndvi.py`: Computes NDVI from Landsat 9 bands B4 and B5.
- [x] `my_plot_raster.py`: Maps NDVI for the whole tile and for Benin City.
- [x] `my_clip_raster.py`: Clips my DEM and NDVI to the study area.
- [x] `my_pixel_coords.py`: Converts a waste point to a pixel row and column and reads that pixel.
- [x] `my_read_values.py`: [one line: what this script does]
- [x] `my_sample_points.py`: Reads the DEM elevation at my 38 waste points.
- [x] `my_zonal_stats.py`: Calculates mean elevation and NDVI for each of the three LGAs.
- [x] `ndvi_tile_map.png` and `ndvi_benin_map.png`: The two NDVI maps.

## How to run it
From the repository root: `uv run Month03/Week12/my_zonal_stats.py`

## What I found
- Inside the study area, elevation runs from 2 to 122 m (mean 43.6 m). My 38 waste points sit at 50 to 99 m (mean 78.7 m).
- Study-area NDVI runs from -0.21 to 0.878 with a mean of 0.495. By LGA, the mean NDVI is Ikpoba-Okha 0.527, Oredo 0.458 and Egor 0.312, so it falls as the built-up share rises.
- Limitation: my NDVI is a dry-season scene (11 January 2025) with no cloud mask, so it reads lower than in the wet season.

## What went wrong and how I fixed it
- My first Landsat download was damaged (52 unreadable blocks in B4 and 100 in B5), which gave a ZIPDecode error. I found the bad blocks with `check_landsat.py` and downloaded the scene again.
- A `-` typed as `=` in the Landsat scaling formula, and `"profile"` in quotes instead of `**profile`, both caused errors. I fixed them by reading the error text.
- My DEM was in EPSG:4326 and the Landsat bands in EPSG:32632, but my study area is EPSG:32631. I reprojected only the DEM and moved my vector layers to the Landsat CRS when combining, so the Landsat pixels were not resampled.

## side notes
- 
- DEM: my_dem.tif (EPSG:4326, 1 arc-second, 3601 x 3601) reprojected to EPSG:32631 at 30 m with bilinear resampling -> data/processed/my_dem_UTM31.tif. Elevation range -9 to 443 m before, -7 to 440 m after. Negative values inland are DEM noise. Covers about 99.5% of the study area (southern edge missing).

- NDVI: Landsat 9 scene LC09_L2SP_189056_20250111 (11 Jan 2025, dry season), (B5 - B4) / (B5 + B4) with the Collection 2 scale 0.0000275 and offset -0.2. Whole tile, EPSG:32632, 30 m, nodata -9999 -> data/processed/ndvi_benin.tif. Range -0.614 to 0.883, tile mean 0.515. No cloud mask (QA band not downloaded).

- DEM clipped to the urban study area: data/processed/dem_benin_urban_UTM31.tif (EPSG:32631, 30 m, 1417 x 1540). 99.5% of the study area covered (tile ends at 6 N). Elevation 2 to 122 m, mean 43.6 m.
- NDVI clipped to the urban study area: data/processed/ndvi_benin_urban_UTM32.tif (EPSG:32632, 30 m, 1427 x 1581). Range -0.21 to 0.878, mean 0.495 (11 Jan 2025, dry season, no cloud mask). Includes non-built land, so not representative of the built-up core.
