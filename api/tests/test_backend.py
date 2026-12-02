from io import BytesIO
import numpy as np
import rasterio
from rasterio.transform import from_origin
from PIL import Image
from fastapi.testclient import TestClient
from backend import create_app


def test_api(tmp_path):
    root=tmp_path/'assets'/'E01'; root.mkdir(parents=True)
    path=root/'ndvi.tif'; a=np.array([[0.,.5],[-.5,np.nan]],dtype='float32')
    with rasterio.open(path,'w',driver='GTiff',width=2,height=2,count=1,dtype='float32',nodata=np.nan,crs='EPSG:3857',transform=from_origin(-100,100,100,100)) as dst: dst.write(a,1)
    ortho=root/'orthomosaic.tif'
    with rasterio.open(ortho,'w',driver='GTiff',width=2,height=2,count=7,dtype='float32',crs='EPSG:3857',transform=from_origin(-100,100,100,100)) as dst:
        dst.write(np.full((7,2,2),.25,dtype='float32')); dst.write(np.array([[255,255],[255,0]],dtype='float32'),7)
        dst.descriptions=('Red','Green','Blue','NIR','Rededge','Panchro',None)
    rows=[{'experiment':'E01','key':k,'href':str(p)} for k,p in [('ndvi',path),('orthomosaic',ortho)]]
    with TestClient(create_app(tmp_path/'catalog.json',test_rows=rows)) as c:
        assert c.get('/health').json()['assets']==2
        assert c.get('/experiments').json()==['E01']
        assert len(c.get('/assets/E01').json())==2
        q={'experiment':'E01','key':'ndvi'}
        assert c.get('/raster/info',params=q).json()['width']==2
        s=c.get('/raster/statistics',params=q).json(); assert s['valid_pixels']==3 and s['mean']==0
        r=c.get('/raster/preview',params=q); assert r.status_code==200
        arr=np.asarray(Image.open(BytesIO(r.content))); assert arr[0,0,0] in (127,128) and arr[1,1,3]==0
        assert c.get('/raster/info',params={'experiment':'E01','key':'../ndvi'}).status_code==404
        assert c.get('/tiles/2/9/0.png',params=q).status_code==422
        r=c.get('/tiles/2/0/0.png',params=q); assert not np.asarray(Image.open(BytesIO(r.content)))[:,:,3].any()
        r=c.get('/tiles/18/131072/131071.png',params=q); assert r.status_code==200
        assert np.asarray(Image.open(BytesIO(r.content)))[:,:,3].any()
        q['key']='orthomosaic'
        assert c.get('/raster/statistics',params=q).json()['valid_pixels']==3
        arr=np.asarray(Image.open(BytesIO(c.get('/raster/preview',params=q).content)))
        assert arr[0,0,0] in (127,128) and arr[1,1,3]==0
        assert c.get('/docs').status_code==200
