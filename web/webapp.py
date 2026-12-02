from pathlib import Path
import os
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from backend import create_app

def app_factory():
    app=create_app(os.environ['UAV_GEOINT_CATALOG'])
    app.mount('/app',StaticFiles(directory=Path(__file__).parent/'static',html=True),name='frontend')
    @app.get('/',include_in_schema=False)
    def index(): return RedirectResponse('app/')
    return app
