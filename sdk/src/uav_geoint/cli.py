import json
from pathlib import Path
import typer
from .config import SpectralConfig
app=typer.Typer(no_args_is_help=True)
catalog_app=typer.Typer(); raster_app=typer.Typer(); spectral_app=typer.Typer(); cog_app=typer.Typer()
app.add_typer(catalog_app,name='catalog'); app.add_typer(raster_app,name='raster'); app.add_typer(spectral_app,name='spectral'); app.add_typer(cog_app,name='cog')
@catalog_app.command('list')
def catalog_list(path:Path):
    from .catalog import list_assets
    typer.echo(json.dumps(list_assets(path),indent=2))
@raster_app.command('info')
def raster_info(path:Path):
    from .raster import info
    typer.echo(json.dumps(info(path),indent=2))
@spectral_app.command('compute')
def spectral_compute(source:Path,output:Path,strict:bool=False):
    from .spectral import compute_rasters
    typer.echo(json.dumps({k:str(v) for k,v in compute_rasters(source,output,SpectralConfig(strict=strict)).items()},indent=2))
@cog_app.command('convert')
def cog_convert(source:Path,destination:Path):
    from .cog import convert
    typer.echo(str(convert(source,destination)))
if __name__=='__main__': app()
