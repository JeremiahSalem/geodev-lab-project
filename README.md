# My Geodev Lab Africa project

>This project identifies formal waste collection points in the Benin city.  This shows an unequal distribution within the city. Waste management authorities, waste collectors, urban planners and the general public to establish new waste collection points, prioritize areas and organize collection routes, find the nearest waste collection points, and trace waste facilities to urban expansion. 

## The Question

>Which part of Benin city are the farthest from a formal waste collection point? 

Built over twelve months with Geodev Lab Africa, cohort one.

## Progress

- [x] Week-1: Project brief with a source link for every dataset
- [x] Week-2: Data Downloaded, opened and described
- [x] Week-4: Reprojected, clipped and quality checked
- [x] Week-5: First spatial analysis 

## Month 2: Python Foundations

- [x] Week-6: set the project with uv and added pandas. [check.py](geoclean\check.py) prints pandas version
- [x] Week-7: [analyse.py](analyse.py) reads [wards.csv](wards.csv) , converts each area and classifies each ward.
- [x] Week-8: [inspect_data.py](inspect_data.py) summarises Building Area Sum and Building count in my data.
- [x] Week-9: Consolidation and refactoring of week8 code

### Month 2 Reflection

>This week 9 finally gave clarity to what I was doing for the last three weeks, separating my code into small functions that does one clear job, easy to name, understand and fix made the difference. I'll review the past weeks with this understanding and see what comes out.

# Month 3: Geospatial Python Automation

- [x] Week-10: GeoPandas. Loaded, checked, clipped and mapped my [waste collection points in Benin City](Month-03\Week-10\waste_points_zoom_map.png) or [waste collection points in Benin City](Month-03\Week-10\waste_points_map.png), in code. 
- [x] Week11: CRS and spatial operations. Reprojected to EPSG:32631, [counted points per LGA](Month-03\Week-11\my_count.py) (Oredo 34, Egor 4, Ikpoba-Okha 0) and [mapped the settlement area beyond 1 km](Month-03\Week-11\uncovered_map.png) of a point. Limitation: the layer has only 38 OSM points, so the results reflect mapping coverage as much as service.
- [x] Week12: Rasters. Computed [NDVI](Month-03\Week-12\ndvi_benin_map.png) from Landsat 9 and summarised [elevation and NDVI per LGA](Month-03\Week-12\my_zonal_stats.py).
- [x] [Week 13](month-03/week-13): Batch processing. `my_batch.py` converts the waste point CSV of every LGA in a folder into a GeoPackage of points and logs each run.




See [project-brief.md](project-brief.md) for the full brief.
