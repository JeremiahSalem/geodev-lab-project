# Data notes

**Week2 Deliverables** GeoDev Lab Africa. Cohort one. Author: Jeremiah Salem

What I downloaded, where it came from, what is in it, and what is wrong with it.

|SN |Dataset |Source |Features |Date |Comment |Size |
|---|---|---|---|---|---|---|
|1 |LGA boundary.shp |[GRID3](https://data.grid3.org/datasets/GRID3::grid3-nga-operational-lga-boundaries/about) |(polygon) 774 |Sept |No nulls in LGA ,Covers my study area fully|645KB |
|2 |OSM Roads.shp |QuickOSM |(line) 56,061 |Sept |Many have no surface tag, so paved and unpaved cannot be separated everywhere,Coverage looks good in built-up area, sparse at the edges.
|3 |Settlement extent.gpkg |[GRID3](https://data.grid3.org/datasets/GRID3::grid3-nga-settlement-extents-v4-1/about) |(blobs)>20000 |sept |null values present  |2GB |
|4 |State boundary.shp |[GRID3](https://data.grid3.org/datasets/GRID3::grid3-nga-operational-lga-boundaries/about) |(polygon)36 |Sept |ok |2.6MB |
|5 |Waste Collection point.kml | [OSM Api](https://overpass-turbo.eu/) |(point)38 |Sept |null values present, incomplete waste collection points since both formal and informal waste points are counted together |12KB | 

**Status** Week2 complete. Reprojection and quality checks in week 3, see [Data-preparation.md](Data.preparation.md)  

## Month03/Week12 Downloaded Datasets and their details
> The table below describes the exact datasets downloaded and used for the Month03/Week12 Independent challenge.

| S/N | Product Name | Scene/Tile Name | Date | Cloud Cover |
|---|---|---|---|---|
| 1 | Landsat 9 OLI-2/TIRS-2 Collection 2 Level-2 | [LC09_L2SP_189056_20250111_20250112_02_T1](PASTE-EARTHEXPLORER-LINK) | 11/01/2025 | <10% |
| 2 | SRTM 1 Arc-Second Global (30 m) | n06_e005_1arc_v3 | February 2000 (acquisition) | N/A |

> Landsat 9, path 189, row 056. Bands used: SR_B3, SR_B4 and SR_B5 (surface reflectance). My first download of this tile (15 February 2026) had damaged blocks in B4 and B5, so I replaced it with this scene.
> The DEM was downloaded from USGS EarthExplorer as tile `n06_e005_1arc_v3.tif`, which covers 5-6 E and 6-7 N, and is saved as `data/raw/my_dem.tif`.




