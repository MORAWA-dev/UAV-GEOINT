import numpy as np
import pytest
import rasterio
from rasterio.transform import from_origin
from uav_geoint.spectral import compute_indices
from uav_geoint.config import SpectralConfig
from uav_geoint.raster import read_window,info
from uav_geoint.cog import convert

def test_ndvi_and_masks():
    r=np.array([[.2,.2,-.2,0,.2]],dtype='float32'); n=np.array([[.6,1.2,.6,0,.6]],dtype='float32')
    valid=np.array([[1,1,1,1,0]],dtype=bool)
    out=compute_indices(r,r,n,r,valid)['ndvi']
    assert out[0,0]==pytest.approx(.5)
    assert np.isfinite(out[0,1]) and np.isnan(out[0,2:]).all()
    assert np.isnan(compute_indices(r,r,n,r,valid,SpectralConfig(strict=True))['ndvi'][0,1])

def test_independent_band_validity():
    r=np.array([.2]); g=np.array([np.nan]); n=np.array([.6])
    a=compute_indices(r,g,n,r,[True]); assert a['ndvi'][0]==pytest.approx(.5); assert np.isnan(a['gndvi'][0])

def test_shapes():
    with pytest.raises(ValueError): compute_indices([1],[1,2],[1],[1],[True])

def test_window_and_cog(tmp_path):
    p=tmp_path/'in.tif'; q=tmp_path/'out.tif'
    a=np.arange(512*512,dtype='float32').reshape(512,512); a[0,0]=np.nan
    with rasterio.open(p,'w',driver='GTiff',width=512,height=512,count=1,dtype='float32',crs='EPSG:32632',transform=from_origin(0,100,.05,.05),nodata=np.nan) as ds: ds.write(a,1)
    assert read_window(p,1,1,3,3).shape==(1,3,3)
    with pytest.raises(ValueError): read_window(p,511,511,3,3)
    convert(p,q); assert info(q)['layout']=='COG'
    with pytest.raises(FileExistsError): convert(p,q)
