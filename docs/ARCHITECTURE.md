# UAV-GEOINT System Architecture

## 1. Architectural Overview

UAV-GEOINT is a layered research and engineering system for
multispectral UAV geospatial information processing and delivery.

The architecture separates scientific computation from geospatial
data storage, application services and interactive visualization.

The research workflow and deployed application have different
computational requirements and execution environments.

## 2. Design Principles

- Separation of concerns.
- Modular scientific software.
- Portable geospatial datasets.
- Standardized data representation.
- Reusable application interfaces.
- Testable software components.
- Non-root container execution.
- Explicit scientific and engineering limitations.

## 3. High-Level Architecture

```mermaid
flowchart TD
    A[Multispectral UAV Imagery]

    subgraph Research[Scientific Processing Environment]
        B[OpenDroneMap]
        C[Orthomosaic DSM DTM]
        D[Spectral Analysis]
        E[Structural Analysis]
        F[Feature Engineering]
        G[Random Forest Classification]
    end

    subgraph Data[Geospatial Data Infrastructure]
        H[Cloud Optimized GeoTIFFs]
        I[STAC Catalog]
    end

    subgraph Services[Application Services]
        J[Python SDK]
        K[Command-Line Interface]
        L[FastAPI Backend]
    end

    subgraph Presentation[Presentation Layer]
        M[Leaflet Web Application]
        N[Browser]
    end

    A --> B
    B --> C
    C --> D
    C --> E
    D --> F
    E --> F
    F --> G
    C --> H
    D --> H
    E --> H
    G --> H
    H --> I
    I --> J
    J --> K
    J --> L
    L --> M
    M --> N
```

## 4. Data Acquisition Layer

The input dataset originates from the Buergewald UAV survey.

The MicaSense RedEdge-P sensor provides five narrow spectral
bands and one panchromatic band.

The project processes existing imagery rather than controlling
a physical aircraft or acquiring new observations.

Aircraft hardware, flight control, autonomous navigation and
mission execution are outside the current implementation.

## 5. Photogrammetric Reconstruction Layer

OpenDroneMap is used to reconstruct georeferenced products
from overlapping UAV imagery.

Principal outputs:

- Multispectral orthomosaic.
- Digital Surface Model (DSM).
- Digital Terrain Model (DTM).

Three completed experiments investigate different dataset sizes.

Reconstruction is performed outside the deployed application.

The Docker application does not contain an OpenDroneMap
processing service.

## 6. Scientific Intelligence Layer

The scientific workflow produces spectral and structural
features from reconstructed geospatial products.

### Spectral Processing

Five narrow spectral bands and six vegetation or color
indices contribute eleven spectral predictors.

### Structural Processing

Five additional predictors are derived from elevation and
relative surface-height products.

### Feature Engineering

A common spatial support is established for the sixteen-feature
dataset.

Raster alignment and valid-data masks are considered before
classification.

### Machine Learning

Four Random Forest configurations evaluate the contribution
of spectral and structural feature groups.

Classification outputs are stored as raster products.

The selected reference labels originate from visual
interpretation, not independent field observations.

Model training and full classification workflows remain
outside the deployed application services.

## 7. Geospatial Data Infrastructure

Scientific products are converted to Cloud Optimized GeoTIFFs.

The deployment contains thirty-four raster assets organized
into three STAC Items.

### Dataset Organization

```text
data/
├── catalog.json
├── E01/
│   └── E01.json
├── E02/
│   └── E02.json
├── E03/
│   └── E03.json
└── assets/
    ├── E01/
    ├── E02/
    └── E03/
```

This diagram shows the principal catalog and asset structure;
additional inventory and metadata files are also present.

Asset references are relative to their associated STAC
documents.

This allows the deployment dataset to be relocated without
depending on its original Google Drive directory.

The current deployment uses local filesystem access.

Remote HTTP range-request performance has not been validated.

## 8. Python SDK

The SDK is implemented as an installable Python package.

```text
sdk/src/uav_geoint/
├── __init__.py
├── config.py
├── catalog.py
├── raster.py
├── spectral.py
├── cog.py
└── cli.py
```

### Module Responsibilities

| Module | Responsibility |
|---|---|
| config.py | Application configuration |
| catalog.py | STAC asset discovery |
| raster.py | Raster metadata and analysis |
| spectral.py | Spectral index computation |
| cog.py | COG-related operations |
| cli.py | Command-line interfaces |

The current SDK exposes selected reusable geospatial
operations.

It does not yet contain the complete photogrammetric,
terrain-processing and machine-learning notebook pipeline.

## 9. REST API

The FastAPI backend provides read-only access to known
geospatial products.

Supported API operations include:

- Service health.
- Experiment discovery.
- Asset inventory.
- Raster metadata.
- Raster statistics.
- Raster previews.
- XYZ raster tiles.

The API uses catalog-defined assets rather than accepting
arbitrary filesystem paths.

Rasterio supports raster access and map reprojection.

The tile endpoint delivers geospatial imagery in a
web-compatible tile representation.

## 10. Web Application

The frontend uses HTML, CSS, JavaScript and Leaflet.

Its primary responsibilities include:

- Experiment selection.
- Raster asset selection.
- Interactive map navigation.
- Raster visualization.
- Display adjustments.
- Metadata presentation.
- Statistical summaries.

The frontend communicates with the FastAPI backend.

It does not perform photogrammetric reconstruction or
train machine-learning models in the browser.

## 11. Deployment Architecture

```mermaid
flowchart TD
    A[MacBook Browser]

    subgraph Host[Local Host]
        B[Localhost Port 8000]
        C[Deployment Dataset]
    end

    subgraph Container[Docker Linux Container]
        D[Uvicorn]
        E[FastAPI and Web Application]
        F[Python SDK]
        G[Rasterio and PySTAC]
    end

    A --> B
    B --> D
    D --> E
    E --> F
    F --> G
    G -->|Read-only mount| C
```

The validated runtime uses:

- Python 3.13.18.
- Linux AMD64 container architecture.
- Non-root user with UID 10001.
- Pinned external Python dependencies.
- Native libexpat1 system dependency.
- Build-time application import validation.
- Docker health checks.

The application is exposed through the host loopback address.

Geospatial assets are mounted read-only and are excluded
from the Docker image.

## 12. Application Request Flow

```mermaid
sequenceDiagram
    participant U as User
    participant W as Web Interface
    participant A as FastAPI
    participant S as STAC Catalog
    participant R as Rasterio
    participant D as COG Dataset

    U->>W: Select experiment and raster
    W->>A: Request metadata or map tiles
    A->>S: Resolve registered asset
    S-->>A: Asset location
    A->>R: Read or reproject raster
    R->>D: Access raster data
    D-->>R: Raster values
    R-->>A: Processed response
    A-->>W: Metadata statistics or image
    W-->>U: Interactive visualization
```

This is a conceptual representation of asset resolution and
raster delivery. The backend may resolve catalog references
during initialization rather than for every individual request.

## 13. Computational Separation

Photogrammetric reconstruction is computationally expensive.

The deployment instead serves precomputed geospatial products.

This separation allows the application to operate with
substantially lower resource requirements than the original
reconstruction workflow.

The validated initial local deployment recorded:

- Container memory: 474.8 MiB.
- CPU utilization: 0.46 percent.
- Docker image size: 524 MB.
- Geospatial assets: 34.

These are sampled observations, not peak-load benchmarks.

## 14. Security and Operational Boundaries

Implemented controls include:

- Non-root execution.
- Read-only data mount.
- Loopback-only host port binding.
- Catalog-based asset access.
- Dependency consistency checks.

The system does not currently implement:

- User authentication.
- Authorization roles.
- Multi-tenant isolation.
- Public API rate limiting.
- Production monitoring infrastructure.
- A comprehensive security audit.

The current release is intended for local research and
engineering demonstration.

## 15. Software Validation

The consolidated Docker image passed five automated tests
without requiring the real deployment dataset.

The local application returned a healthy service response
with thirty-four available assets.

The tested E01 NDVI statistics remained consistent between
the original research environment and the Docker deployment.

Remote GitHub Actions CI passed on commit `8fed871` in 54 seconds. Production scalability remains unverified.

## 16. Future Architectural Extensions

Potential extensions include:

- Automated raw-image ingestion.
- Asynchronous photogrammetric processing.
- Background job management.
- Object storage integration.
- Remote COG access.
- Additional scientific processing modules.
- Multi-date and multi-site analysis.
- Authentication and authorization.
- UAV mission-planning integration.

These are proposed architectural extensions and are not
implemented capabilities of version 0.1.0.
