from pathlib import Path
import numpy as np
import rasterio
from .config import SpectralConfig

def compute_indices(red, green, nir, rededge, valid, config=None):
    cfg = config or SpectralConfig()
    R,G,N,RE = [np.asarray(b,dtype=np.float32) for b in (red,green,nir,rededge)]
    valid=np.asarray(valid,dtype=bool)
    if any(b.shape!=valid.shape for b in (R,G,N,RE)):
        raise ValueError("Band and mask shapes differ")
    def ratio(num, den, *bands):
        mask=valid & np.isfinite(num) & np.isfinite(den) & (np.abs(den)>cfg.epsilon)
        for b in bands:
            mask &= np.isfinite(b) & (b>=0)
            if cfg.strict: mask &= b<=1
        out=np.full(valid.shape,np.nan,dtype=np.float32)
        np.divide(num,den,out=out,where=mask)
        return out
    return {'ndvi':ratio(N-R,N+R,N,R), 'ndre':ratio(N-RE,N+RE,N,RE),
            'gndvi':ratio(N-G,N+G,N,G), 'savi':ratio(1.5*(N-R),N+R+0.5,N,R),
            'evi2':ratio(2.5*(N-R),N+2.4*R+1,N,R), 'ngrdi':ratio(G-R,G+R,G,R)}

def compute_rasters(source, output, config=None):
    from contextlib import ExitStack
    output=Path(output)
    output.mkdir(parents=True,exist_ok=True)
    names=('ndvi','ndre','gndvi','savi','evi2','ngrdi')
    paths={name:output/f'{name}.tif' for name in names}
    if any(p.exists() for p in paths.values()): raise FileExistsError('Choose a fresh output directory')
    with rasterio.open(source) as src, ExitStack() as stack:
        # Explicit contract: ODM Red, Green, Blue, NIR, Rededge, Panchro, alpha.
        expected=('red','green','blue','nir','rededge','panchro')
        if src.count!=7 or tuple((x or '').lower() for x in src.descriptions[:6])!=expected:
            raise ValueError('Expected verified seven-band ODM orthomosaic')
        profile=dict(driver='GTiff',width=src.width,height=src.height,count=1,dtype='float32',crs=src.crs,transform=src.transform,nodata=np.nan,compress='deflate',tiled=True,blockxsize=256,blockysize=256)
        writers={k:stack.enter_context(rasterio.open(p,'w',**profile)) for k,p in paths.items()}
        for k,dst in writers.items(): dst.set_band_description(1,k.upper())
        for _,win in src.block_windows(1):
            r,g,n,re=src.read([1,2,4,5],window=win)
            valid=src.read(7,window=win)>0
            for k,a in compute_indices(r,g,n,re,valid,config).items(): writers[k].write(a,1,window=win)
    return paths
