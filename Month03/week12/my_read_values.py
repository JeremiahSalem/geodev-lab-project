import rasterio
import numpy as np

with rasterio.open("data/raw/my_dem.tif") as src:
    elevation = src.read(1)
    print("Array shape:", elevation.shape)
    print("Smallest value:", elevation.min())
    print("Largest value:", elevation.max())
    
    elevation = src.read(1, masked=True)
    print("Smallest real value:", round(float(elevation.min()), 1))
    print("Largest:", round(float(elevation.max()), 1))
    print("mean:", round(float(elevation.mean()), 1))
    print("Nodaata cells:", int(elevation.mask.sum()))