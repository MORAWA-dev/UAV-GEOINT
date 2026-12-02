from pathlib import Path
import numpy as np
import rasterio
from rasterio.shutil import copy

def convert(source, destination):
    destination=Path(destination)
    if destination.exists(): raise FileExistsError(destination)
    destination.parent.mkdir(parents=True,exist_ok=True)
    try:
        copy(source,destination,driver='COG',COMPRESS='DEFLATE',BLOCKSIZE=256,OVERVIEW_RESAMPLING='NEAREST')
        with rasterio.open(source) as a, rasterio.open(destination) as b:
            assert (a.shape,a.count,a.crs,a.transform,a.dtypes,a.descriptions)==(b.shape,b.count,b.crs,b.transform,b.dtypes,b.descriptions)
            assert np.array_equal(np.asarray(a.nodatavals,dtype=float),np.asarray(b.nodatavals,dtype=float),equal_nan=True)
            assert a.colorinterp==b.colorinterp
            assert b.tags(ns='IMAGE_STRUCTURE').get('LAYOUT')=='COG'
            for _,w in b.block_windows(1):
                assert np.array_equal(a.read(window=w),b.read(window=w),equal_nan=True)
                assert np.array_equal(a.read_masks(window=w),b.read_masks(window=w))
    except Exception:
        destination.unlink(missing_ok=True)
        raise
    return destination
