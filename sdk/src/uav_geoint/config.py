from pathlib import Path
from pydantic import BaseModel, Field

class SpectralConfig(BaseModel):
    epsilon: float = Field(default=1e-6, gt=0)
    strict: bool = False

class ProjectConfig(BaseModel):
    catalog: Path
    spectral: SpectralConfig = Field(default_factory=SpectralConfig)
