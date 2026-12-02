import rasterio
from rasterio.windows import Window

def info(path):
    with rasterio.open(path) as src:
        return dict(width=src.width, height=src.height, bands=src.count,
                    crs=str(src.crs), descriptions=list(src.descriptions),
                    transform=list(src.transform), dtypes=list(src.dtypes),
                    overviews=src.overviews(1), layout=src.tags(ns="IMAGE_STRUCTURE").get("LAYOUT"))

def read_window(path, col, row, width, height, bands=(1,)):
    with rasterio.open(path) as src:
        if min(col,row)<0 or min(width,height)<=0 or col+width>src.width or row+height>src.height:
            raise ValueError("Window outside raster grid")
        return src.read(list(bands), window=Window(col,row,width,height), masked=True)
