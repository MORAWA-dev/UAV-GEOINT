"""Read-only, catalog-backed API for the verified UAV-GEOINT products."""
from pathlib import Path
from io import BytesIO
import math
import os
import numpy as np
import rasterio
from rasterio.enums import Resampling, ColorInterp
from rasterio.windows import Window, from_bounds
from rasterio.transform import from_bounds as grid_transform
from rasterio.warp import transform_bounds, reproject
from PIL import Image
from fastapi import FastAPI, HTTPException, Query, Response

MAX_SOURCE_PIXELS = 10_000_000
WORLD = 20037508.342789244
INDICES = {'ndvi','ndre','gndvi','savi','evi2','ngrdi'}


def bands_for(src, key):
    if key == 'orthomosaic':
        expected = ('red','green','blue','nir','rededge','panchro')
        if src.count != 7 or tuple((x or '').lower() for x in src.descriptions[:6]) != expected:
            raise HTTPException(422, 'Unexpected ODM band layout')
        return [1,2,3]
    if src.count != 1:
        raise HTTPException(422, 'Preview supported for orthomosaic and single-band assets')
    return [1]


def read_valid(src, bands, key, window=None, shape=None):
    options = {'window': window, 'resampling': Resampling.nearest}
    if shape is not None:
        options['out_shape'] = (len(bands), *shape)
    data = src.read(bands, masked=True, **options).astype('float32').filled(np.nan)
    if key == 'orthomosaic':
        alpha = src.read(7, window=window, resampling=Resampling.nearest,
                         **({'out_shape': shape} if shape is not None else {}))
        data[:, ~(alpha > 0)] = np.nan
    data[~np.isfinite(data)] = np.nan
    return data


def rgba(data, key, fixed=False):
    valid = np.all(np.isfinite(data), axis=0)
    rgb = np.zeros((*valid.shape, 3), dtype=np.uint8)
    if key.endswith('_class'):
        valid &= np.isin(data[0], [1,2])
        # Class 1 and 2 displayed separately, without asserting field truth.
        rgb[data[0] == 1] = [42,140,72]
        rgb[data[0] == 2] = [171,120,65]
    elif key == 'common_support':
        rgb[data[0] == 1] = [42,140,72]
        valid &= np.isin(data[0], [0,1])
    else:
        for i in range(3):
            v = data[min(i, len(data)-1)]
            if key == 'orthomosaic': lo, hi = 0., 0.5
            elif key in INDICES: lo, hi = -1., 1.
            elif key.endswith('_vegetation_vote') or key.endswith('_ambiguity'): lo, hi = 0., 1.
            elif fixed: raise HTTPException(422, 'No fixed tile style for this asset')
            elif valid.any(): lo, hi = np.percentile(v[valid], [2,98])
            else: lo, hi = 0., 1.
            scaled = np.clip((v-lo)/max(float(hi-lo),1e-8),0,1)
            rgb[:,:,i] = np.rint(np.where(valid, scaled, 0)*255).astype('uint8')
    rgb[~valid] = 0
    return np.dstack([rgb, valid.astype('uint8')*255])


def png(data, key, fixed=False):
    f = BytesIO(); Image.fromarray(rgba(data,key,fixed)).save(f, format='PNG')
    return Response(f.getvalue(), media_type='image/png')


def tile_data(src, key, z, x, y):
    bands = bands_for(src,key)
    size = 2**z
    if not (0 <= x < size and 0 <= y < size):
        raise HTTPException(422, 'Tile coordinates outside XYZ grid')
    span = 2*WORLD/size
    left = -WORLD + x*span; top = WORLD-y*span
    bounds = (left,top-span,left+span,top)
    dest = np.full((len(bands),256,256),np.nan,dtype='float32')
    # Compute the clipped native source window; don't load a full large raster blindly.
    if src.transform.b != 0 or src.transform.d != 0 or src.transform.a <= 0 or src.transform.e >= 0:
        raise HTTPException(422,'Only north-up source grids supported')
    # The project is in UTM zone 32N; clip in Web Mercator before transforming
    # to avoid projecting world-scale tile corners into invalid UTM coordinates.
    sb = transform_bounds(src.crs,'EPSG:3857',*src.bounds,densify_pts=21)
    intersection = (max(bounds[0],sb[0]),max(bounds[1],sb[1]),min(bounds[2],sb[2]),min(bounds[3],sb[3]))
    if intersection[0] >= intersection[2] or intersection[1] >= intersection[3]: return dest
    native = transform_bounds('EPSG:3857',src.crs,*intersection,densify_pts=21)
    w = from_bounds(*native,transform=src.transform)
    col = max(0,math.floor(w.col_off)-2); row = max(0,math.floor(w.row_off)-2)
    end_col = min(src.width,math.ceil(w.col_off+w.width)+2)
    end_row = min(src.height,math.ceil(w.row_off+w.height)+2)
    if end_col <= col or end_row <= row: return dest
    win = Window(col,row,end_col-col,end_row-row)
    if win.width*win.height > MAX_SOURCE_PIXELS:
        raise HTTPException(413,'Native window exceeds pixel budget')
    data = read_valid(src,bands,key,window=win)
    for i in range(len(bands)):
        reproject(data[i],dest[i],src_transform=src.window_transform(win),src_crs=src.crs,
                  src_nodata=np.nan,dst_transform=grid_transform(*bounds,256,256),
                  dst_crs='EPSG:3857',dst_nodata=np.nan,resampling=Resampling.nearest)
    return dest


def statistics(src,key,band):
    if band > src.count: raise HTTPException(422,'Band outside raster')
    if src.width*src.height > MAX_SOURCE_PIXELS: raise HTTPException(413,'Raster exceeds pixel budget')
    count=0; mean=0.; m2=0.; lo=math.inf; hi=-math.inf
    for _, win in src.block_windows(band):
        a=read_valid(src,[band],key,window=win)[0]; v=a[np.isfinite(a)].astype('float64')
        if not v.size: continue
        n=v.size; avg=float(v.mean()); delta=avg-mean; new=count+n
        m2 += float(((v-avg)**2).sum()) + delta**2*count*n/new
        mean += delta*n/new; count=new
        lo=min(lo,float(v.min())); hi=max(hi,float(v.max()))
    return {'band':band,'valid_pixels':int(count),'mean':mean if count else None,
            'min':lo if count else None,'max':hi if count else None,
            'std':math.sqrt(max(0,m2/count)) if count else None}


def create_app(catalog_path, *, test_rows=None):
    from uav_geoint.raster import info
    catalog_path=Path(catalog_path).absolute()
    if test_rows is None:
        from uav_geoint.catalog import list_assets
        rows=list_assets(catalog_path)
    else: rows=test_rows
    root=(catalog_path.parent/'assets').resolve()
    assets={}
    for r in rows:
        path=Path(r['href']); ident=(r['experiment'],r['key'])
        if not path.is_file() or not path.resolve().is_relative_to(root):
            raise ValueError(f'Invalid local asset: {ident}')
        if ident in assets: raise ValueError(f'Duplicate asset: {ident}')
        assets[ident]=path
    app=FastAPI(title='UAV-GEOINT API',version='0.1.0')
    def lookup(experiment,key):
        if (experiment,key) not in assets: raise HTTPException(404,'Unknown catalog asset')
        return assets[experiment,key]
    @app.get('/health')
    def health(): return {'status':'ok','assets':len(assets)}
    @app.get('/experiments')
    def experiments(): return sorted({e for e,k in assets})
    @app.get('/assets/{experiment}')
    def list_experiment(experiment:str):
        keys=sorted(k for e,k in assets if e==experiment)
        if not keys: raise HTTPException(404,'Unknown experiment')
        return [{'experiment':experiment,'key':k} for k in keys]
    @app.get('/raster/info')
    def raster_info(experiment:str,key:str):
        path=lookup(experiment,key); result=info(path)
        with rasterio.open(path) as src:
            result['bounds_wgs84']=list(transform_bounds(src.crs,'EPSG:4326',*src.bounds,densify_pts=21))
        return result
    @app.get('/raster/statistics')
    def raster_stats(experiment:str,key:str,band:int=Query(1,ge=1)):
        with rasterio.open(lookup(experiment,key)) as src: return statistics(src,key,band)
    @app.get('/raster/preview',response_class=Response)
    def preview(experiment:str,key:str,max_size:int=Query(512,ge=32,le=1024)):
        with rasterio.open(lookup(experiment,key)) as src:
            bands=bands_for(src,key); factor=min(1,max_size/max(src.width,src.height))
            shape=(max(1,round(src.height*factor)),max(1,round(src.width*factor)))
            return png(read_valid(src,bands,key,shape=shape),key)
    @app.get('/tiles/{z}/{x}/{y}.png',response_class=Response)
    def tiles(z:int,x:int,y:int,experiment:str,key:str):
        if not 0<=z<=24: raise HTTPException(422,'Zoom outside 0–24')
        if not (key=='orthomosaic' or key in INDICES or key.endswith(('_class','_vegetation_vote','_ambiguity')) or key=='common_support'):
            raise HTTPException(422,'No fixed tile style for this asset')
        with rasterio.open(lookup(experiment,key)) as src: return png(tile_data(src,key,z,x,y),key,fixed=True)
    return app


def app_factory():
    return create_app(os.environ['UAV_GEOINT_CATALOG'])
