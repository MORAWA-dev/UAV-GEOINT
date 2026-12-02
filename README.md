# UAV-GEOINT

### Multispectral UAV Geospatial Intelligence Platform

![Version](https://img.shields.io/badge/version-0.1.0-blue)
![Python](https://img.shields.io/badge/Python-3.13-blue)
![Docker](https://img.shields.io/badge/Docker-supported-2496ED)
![Tests](https://img.shields.io/badge/local_tests-5_passed-green)
![Status](https://img.shields.io/badge/status-research_prototype-orange)


[![CI](https://github.com/MORAWA-dev/UAV-GEOINT/actions/workflows/ci.yml/badge.svg)](https://github.com/MORAWA-dev/UAV-GEOINT/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/MORAWA-dev/UAV-GEOINT)](https://github.com/MORAWA-dev/UAV-GEOINT/releases)
[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)

## Overview

UAV-GEOINT is a research and engineering platform for transforming
multispectral unmanned aerial vehicle (UAV) imagery into structured
geospatial products, scientific analyses and interactive information
services.

The project combines photogrammetry, remote sensing, machine learning,
cloud-native geospatial data engineering and modular software
development.

Its primary application is high-resolution agricultural and
environmental monitoring.


## Application Demonstration

![UAV-GEOINT interactive geospatial dashboard](docs/images/optimized/01_dashboard_rgb.jpg)

The interactive application provides access to
multispectral orthomosaics, elevation models,
spectral indices, classification products and
raster statistics.

[Explore the complete demonstration gallery](docs/DEMONSTRATION.md).

## Project Highlights

| Metric | Result |
|---|---:|
| Completed photogrammetric experiments | 3 |
| Largest processed image subset | 1,500 images |
| Largest reconstructed footprint | 6,188.76 m² |
| Nominal spatial resolution | 5 cm |
| Scientific predictors | 16 |
| Random Forest configurations | 4 |
| Cloud Optimized GeoTIFF assets | 34 |
| STAC Items | 3 |
| REST API paths | 7 |
| Automated tests | 5 passed |
| Remote GitHub Actions CI | Passed |
| Independent archive deployment | Passed |

The classification experiments use image-derived
reference labels. The results do not establish
independent field accuracy or cross-site generalization.

Original imagery: [Buergewald UAV dataset](https://github.com/idt-fhac/odm_data_buergewald).

## Objectives

- Reconstruct geospatial products from multispectral UAV imagery.
- Extract spectral and structural information.
- Investigate vegetation and exposed soil classification.
- Evaluate photogrammetric computational scaling.
- Standardize geospatial products using COG and STAC.
- Develop reusable scientific software through a Python SDK and CLI.
- Deliver geospatial information through a REST API and web application.
- Establish a portable containerized deployment.

## System Architecture

```mermaid
flowchart TD
    A[Multispectral UAV Imagery]
    B[OpenDroneMap Photogrammetry]
    C[Orthomosaic DSM DTM]
    D[Spectral and Structural Analysis]
    E[Machine Learning Classification]
    F[Cloud Optimized GeoTIFF]
    G[STAC Catalog]
    H[Python SDK and CLI]
    I[FastAPI Backend]
    J[Leaflet Web Application]
    K[Docker Deployment]

    A --> B
    B --> C
    C --> D
    D --> E
    C --> F
    D --> F
    E --> F
    F --> G
    G --> H
    H --> I
    I --> J
    K -. Packages .-> H
    K -. Packages .-> I
    K -. Packages .-> J
```

The scientific processing pipeline was developed in research notebooks.
The deployed application consumes previously generated geospatial
products.

Automated raw-image ingestion and photogrammetric processing are
not currently integrated into the web application.

## Core Capabilities

### Photogrammetry

- Multispectral orthomosaic reconstruction
- Digital Surface Model (DSM)
- Digital Terrain Model (DTM)
- Approximately 5 cm orthomosaic pixel resolution
- Computational scaling experiments

### Spectral Analysis

- NDVI
- NDRE
- GNDVI
- SAVI
- EVI2
- NGRDI

### Structural Analysis

- Surface elevation
- Terrain elevation
- Signed normalized surface height
- Surface slope
- Local elevation variability
- Detrended surface roughness

### Machine Learning

- Random Forest classification
- Vegetation and exposed soil mapping
- Spatially separated reference partitions
- Comparative feature ablation experiments
- Classification disagreement analysis

### Geospatial Data Engineering

- Cloud Optimized GeoTIFF (COG)
- SpatioTemporal Asset Catalog (STAC)
- Portable relative asset references
- Raster metadata and statistics
- Window-based raster access

### Software Engineering

- Modular Python SDK
- Command-line interface
- FastAPI REST backend
- Interactive Leaflet web application
- XYZ raster tiles
- Automated tests
- Docker containerization
- GitHub Actions CI configuration

## Experimental Dataset

The project uses the publicly available Buergewald multispectral
UAV dataset acquired using a MicaSense RedEdge-P sensor.

Source repositories:

- https://github.com/OpenDroneMap/odm_data_buergewald
- https://github.com/idt-fhac/odm_data_buergewald

The dataset contains five narrow spectral bands and one
panchromatic band.

The experiments represent different spatial subsets of the same
acquisition, not a temporal monitoring sequence.

## Photogrammetric Scaling Results

| Experiment | Capture Groups | Image Files | Runtime | Mapped Area |
|---|---:|---:|---:|---:|
| E01 | 24 | 144 | 15.50 min | 925 m² |
| E02 | 100 | 600 | 29.26 min | 2,778 m² |
| E03 | 250 | 1,500 | 65.57 min | 6,189 m² |

These results were obtained in the research computing environment.
They are experimental measurements rather than universal performance
benchmarks.

## Machine Learning Experiments

Four Random Forest configurations were evaluated.

| Model | Features | Test Macro-F1 |
|---|---|---:|
| M01 | RGB and NGRDI | 0.9850 |
| M02 | Spectral features | 1.0000 |
| M03 | Spectral and DSM features | 1.0000 |
| M04 | Spectral, DSM and nDSM features | 1.0000 |

M02 was selected as the simpler model among the configurations
with equivalent validation performance.

The reference labels were visually interpreted.
These scores do not establish independent field accuracy or
generalization to unseen agricultural sites.

No improvement from structural features was observed on the
selected validation and test reference samples.

## Cloud-Native Geospatial Products

The deployment dataset contains 34 COG assets organized into
three STAC Items.

| Experiment | Assets |
|---|---:|
| E01 | 28 |
| E02 | 3 |
| E03 | 3 |
| Total | 34 |

The products include orthomosaics, elevation models, spectral
indices, structural features and classification outputs.

The dataset is mounted separately from the Docker image.

## Repository Structure

```text
UAV-GEOINT/
├── .github/workflows/
├── sdk/
│   ├── src/uav_geoint/
│   ├── tests/
│   └── pyproject.toml
├── api/
│   ├── backend.py
│   └── tests/
├── web/
│   ├── webapp.py
│   └── static/
├── docs/
├── validation/
├── data/
├── Dockerfile
├── compose.yaml
├── requirements.txt
├── requirements.lock.txt
└── README.md
```

The data directory is excluded from Git and Docker build contexts.

## Quick Start

### Requirements

- Docker with Docker Compose
- Deployment dataset containing the STAC catalog and COG assets
- Internet access for the initial image build
- Internet access for the Leaflet CDN

A GPU is not required for the deployed application.

The application does not require OpenDroneMap at runtime.

### Build

```bash
docker compose build
```

### Run Tests

```bash
docker compose run --rm --no-deps app \
  python -m pytest -q -p no:cacheprovider \
  /app/sdk/tests /app/api/tests
```

### Start

```bash
docker compose up -d --wait
```

### Verify

```bash
curl -fsS http://localhost:8000/health
```

Expected response for the complete deployment dataset:

```json
{"status":"ok","assets":34}
```

### Access the Application

- Dashboard: http://localhost:8000/app/
- API documentation: http://localhost:8000/docs
- OpenAPI schema: http://localhost:8000/openapi.json

### Stop

```bash
docker compose down
```

## REST API

| Endpoint | Purpose |
|---|---|
| /health | Service health |
| /experiments | Experiment inventory |
| /assets/{experiment} | Experiment assets |
| /raster/info | Raster metadata |
| /raster/statistics | Raster statistics |
| /raster/preview | Raster preview |
| /tiles/{z}/{x}/{y}.png | Raster map tiles |

Example:

```bash
curl "http://localhost:8000/raster/statistics?experiment=E01&key=ndvi&band=1"
```

## Command-Line Interface

```bash
docker compose run --rm --no-deps app uav-geoint --help
```

Available command groups:

- catalog
- raster
- spectral
- cog

## Local Deployment Validation

The application was successfully deployed using Docker on an
Intel MacBook Air with 8 GB RAM.

| Metric | Observed Result |
|---|---|
| Python | 3.13.18 |
| Container architecture | linux/amd64 |
| Automated tests | 5 passed |
| Container health | Healthy |
| Execution user | Non-root |
| Sampled container RAM | 474.8 MiB |
| Sampled CPU utilization | 0.46% |
| Observed Docker image size | 524 MB |
| Available assets | 34 |

Resource measurements are individual observations from the
initial validated deployment, not peak-load benchmarks.

## Numerical Consistency

The E01 NDVI product was evaluated in both the research
environment and the local Docker deployment.

| Metric | Verified Value |
|---|---:|
| Valid pixels | 370323 |
| Mean | 0.5793337336712701 |
| Minimum | -0.9820356965065002 |
| Maximum | 0.9989390969276428 |
| Standard deviation | 0.24529423823667335 |

All five numerical consistency checks passed.

This establishes consistency for the tested raster statistics,
not absolute scientific accuracy.

## Reproducibility

The project includes:

- Pinned Python runtime version
- Pinned external Python dependencies
- Containerized execution
- Native system dependency installation
- Non-root runtime configuration
- Build-time application import tests
- Automated SDK and API tests
- Deployment validation records

Complete bit-for-bit build reproducibility has not been established.

The base image digest, OS packages and package artifact hashes
are not fully locked.

The GitHub Actions workflow passed its first remote execution
on the initial release commit 8fed871 in 54 seconds.

## Limitations

- No independent ground control or positional accuracy validation.
- No independent field reference measurements for classification.
- No established cross-site model generalization.
- No validated absolute crop-height estimation.
- No automated raw-image upload and reconstruction service.
- No authentication or multi-user management.
- No public cloud deployment validation.
- No production load or concurrency testing.
- Known initial visualization and layout limitations.
- A non-blocking Starlette test-client deprecation warning.

UAV-GEOINT is a functional research and engineering prototype,
not a production-certified agricultural decision system.

## Technology Stack

| Domain | Technologies |
|---|---|
| Photogrammetry | OpenDroneMap |
| Remote Sensing | MicaSense RedEdge-P, QGIS |
| Scientific Computing | Python, NumPy |
| Geospatial Processing | Rasterio, GDAL |
| Machine Learning | Scikit-learn |
| Data Standards | GeoTIFF, COG, STAC |
| SDK and CLI | Python, Typer |
| API | FastAPI, Pydantic, Uvicorn |
| Frontend | JavaScript, Leaflet, HTML, CSS |
| Testing | Pytest |
| Deployment | Docker, Docker Compose |
| Continuous Integration | GitHub Actions |

## Roadmap

Potential future development:

- Automated UAV imagery ingestion
- Background photogrammetric processing
- Multi-date vegetation monitoring
- Improved spectral visualization
- Field-validated agricultural indicators
- Object storage and remote COG access
- Scalable processing infrastructure
- Integration with UAV mission planning systems

## Project Status

Version 0.1.0 represents the first validated local deployment
of the UAV-GEOINT research prototype.

Version 0.1.0 has been published as a source-only release.
Software licensing and citation metadata are available.
Processed dataset and prebuilt container redistribution
remain subject to separate review.


## Documentation

- [Demonstration Gallery](docs/DEMONSTRATION.md)

- [System Architecture](docs/ARCHITECTURE.md)
- [Scientific Methodology](docs/METHODOLOGY.md)
- [Experimental Results](docs/RESULTS.md)
- [Dataset Documentation](docs/DATA.md)
- [Deployment Guide](docs/DEPLOYMENT.md)
- [Scientific and Engineering Limitations](docs/LIMITATIONS.md)
- [Changelog](CHANGELOG.md)

## Author

**Ibrahim Kabore**

- GitHub: https://github.com/MORAWA-dev
- ORCID: https://orcid.org/0009-0006-1008-5628

## Citation

If you use UAV-GEOINT in your research, please
cite the software using the metadata provided in
[CITATION.cff](CITATION.cff).

## Licensing

- Software: [Apache-2.0](LICENSE).
- Documentation: [CC BY 4.0](DOCUMENTATION_LICENSE.md).
- Dataset: [Dataset licensing information](DATA_LICENSE.md).
- External software: [Third-party acknowledgements](THIRD_PARTY_NOTICES.md).

## Acknowledgements

The project acknowledges the original Buergewald
dataset providers, OpenDroneMap contributors and
the open-source scientific software community.

See [AUTHORS.md](AUTHORS.md) for contribution
and AI-assisted development information.


## Documentation

- [System Architecture](docs/ARCHITECTURE.md)
- [Scientific Methodology](docs/METHODOLOGY.md)
- [Experimental Results](docs/RESULTS.md)
- [Dataset Documentation](docs/DATA.md)
- [Deployment Guide](docs/DEPLOYMENT.md)
- [Scientific and Engineering Limitations](docs/LIMITATIONS.md)
- [Changelog](CHANGELOG.md)

## Author

**Ibrahim Kabore**

- GitHub: https://github.com/MORAWA-dev
- ORCID: https://orcid.org/0009-0006-1008-5628

## Citation

If you use UAV-GEOINT in your research, please
cite the software using the metadata provided in
[CITATION.cff](CITATION.cff).

## Licensing

- Software: [Apache-2.0](LICENSE).
- Documentation: [CC BY 4.0](DOCUMENTATION_LICENSE.md).
- Dataset: [Dataset licensing information](DATA_LICENSE.md).
- External software: [Third-party acknowledgements](THIRD_PARTY_NOTICES.md).

## Acknowledgements

The project acknowledges the original Buergewald
dataset providers, OpenDroneMap contributors and
the open-source scientific software community.

See [AUTHORS.md](AUTHORS.md) for contribution
and AI-assisted development information.
