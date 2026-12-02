# UAV-GEOINT Deployment Guide

## 1. Overview

UAV-GEOINT v0.1.0 provides a containerized application
for exploring previously processed multispectral
UAV geospatial products.

The application integrates a Python SDK, FastAPI
backend, Leaflet frontend and local COG/STAC dataset.

Photogrammetric reconstruction and model training
are performed separately in the research environment.

Neither OpenDroneMap nor a GPU is required to run
the deployed application.

## 2. System Requirements

### Validated Host Environment

| Component | Configuration |
|---|---|
| Host computer | Intel MacBook Air |
| Physical memory | 8 GB |
| Docker Engine | 29.8.2 |
| Docker Compose | 5.7.1 |
| Container architecture | linux/amd64 |
| Allocated CPU | 4 logical cores |
| Allocated Docker memory | Approximately 3.82 GiB |
| Python runtime | 3.13.18 |
| GPU | Not required |

These values describe the tested environment.
They are not established minimum system requirements.

### Recommended Resources

- Docker with Docker Compose.
- Approximately 4 GB of allocated Docker memory.
- At least 5 GB of available disk space.
- Internet access for the initial image build.
- Internet access for the Leaflet CDN.
- Compatible processed deployment dataset.

Other host operating systems and CPU architectures
have not been independently validated.

## 3. Repository Preparation

The deployment directory must contain:

```text
UAV-GEOINT/
├── sdk/
├── api/
├── web/
├── data/
├── Dockerfile
├── compose.yaml
├── requirements.txt
└── requirements.lock.txt
```

The data directory must contain the STAC catalog,
associated STAC Items and raster assets.

The source repository alone does not include the
complete processed dataset.

A separate deployment dataset is required.

## 4. Docker Environment Verification

Start Docker Desktop if using macOS:

```bash
open -a Docker
```

Verify the Docker environment:

```bash
docker --version
docker compose version
docker info
docker compose config --quiet
```

Docker Engine must be running before building
or starting the application.

## 5. Build the Application

From the repository root:

```bash
docker compose build
```

The Dockerfile performs the following operations:

1. Loads the Python 3.13.18 slim image.
2. Installs the native libexpat1 system dependency.
3. Installs pinned external Python dependencies.
4. Builds and installs the UAV-GEOINT SDK.
5. Validates Python dependency consistency.
6. Copies backend and frontend source files.
7. Configures non-root execution.
8. Normalizes source file access permissions.
9. Verifies application and Rasterio imports.

The geospatial dataset is excluded from the
Docker build context.

The dataset is mounted separately at runtime.

## 6. Dependency Management

Two dependency files are provided:

### requirements.txt

Records the direct application dependencies.

### requirements.lock.txt

Records 58 pinned external dependency entries
from the validated environment.

The UAV-GEOINT SDK is installed separately
from its source directory.

This avoids machine-dependent installation
references in the dependency snapshot.

Dependency version pinning improves reproducibility.

However, the base image digest, OS package versions,
build dependencies and package artifact hashes are
not completely locked.

## 7. Automated Software Testing

Run the SDK and API tests:

```bash
docker compose run --rm --no-deps app \
  python -m pytest -q \
  -p no:cacheprovider \
  /app/sdk/tests /app/api/tests
```

The validated release passed five automated tests.

The test suite also passed without mounting
the real deployment dataset.

### Dataset-Independent Testing

Build and test a standalone image:

```bash
docker build -t uav-geoint-test .

docker run --rm --entrypoint python \
  uav-geoint-test \
  -m pytest -q \
  -p no:cacheprovider \
  /app/sdk/tests /app/api/tests
```

This reproduces the principal testing commands
used by the configured CI workflow.

## 8. Start the Application

```bash
docker compose up -d --wait
```

Inspect the container status:

```bash
docker compose ps
```

The expected container health state is healthy.

Inspect the service logs:

```bash
docker compose logs --tail=100 app
```

## 9. Verify API Connectivity

```bash
curl -fsS http://localhost:8000/health
```

Expected response for the complete deployment dataset:

```json
{"status":"ok","assets":34}
```

This verifies service accessibility and catalog
inventory.

It does not independently validate every raster value.

## 10. Access the Web Application

Open the following URL in a browser:

http://localhost:8000/app/

On macOS:

```bash
open http://localhost:8000/app/
```

Additional interfaces:

| Interface | Address |
|---|---|
| Dashboard | http://localhost:8000/app/ |
| Swagger UI | http://localhost:8000/docs |
| OpenAPI schema | http://localhost:8000/openapi.json |
| Service health | http://localhost:8000/health |

The Leaflet frontend requires access to its
external CDN resources.

## 11. Command-Line Interface

Inspect the available commands:

```bash
docker compose run --rm --no-deps app \
  uav-geoint --help
```

Available command groups:

- catalog
- raster
- spectral
- cog

Individual command-group help is available:

```bash
docker compose run --rm --no-deps app \
  uav-geoint catalog --help
```

## 12. Scientific Numerical Verification

Request E01 NDVI statistics:

```bash
curl -fsS \
  "http://localhost:8000/raster/statistics?experiment=E01&key=ndvi&band=1"
```

Expected reference values:

| Metric | Reference |
|---|---:|
| Valid pixels | 370323 |
| Mean | 0.5793337336712701 |
| Minimum | -0.9820356965065002 |
| Maximum | 0.9989390969276428 |
| Standard deviation | 0.24529423823667335 |

These five statistics matched between the
research environment and local Docker deployment.

Small floating-point differences may occur
in other computing environments.

A tolerance of 1e-8 was used for the tested
floating-point comparisons.

This verification establishes numerical
consistency for the tested product rather
than independent scientific accuracy.

## 13. Monitor Resource Consumption

```bash
docker stats --no-stream
docker compose images
```

Initial validated deployment observations:

| Metric | Value |
|---|---|
| Container RAM | 474.8 MiB |
| CPU utilization | 0.46 percent |
| Image size | 524 MB |
| Available assets | 34 |

These are individual observations rather
than representative workload benchmarks.

## 14. Troubleshooting

### Docker daemon unavailable

Typical error:

```text
failed to connect to the docker API
```

Cause:

Docker Engine is not running.

Resolution:

Start Docker Desktop and verify:

```bash
docker info
```

### Missing Python dependency

Previously observed error:

```text
uav-geoint 0.1.0 requires typer,
which is not installed.
```

Cause:

The original deployment dependency inventory
omitted an SDK dependency while installing the
SDK using the no-deps option.

Resolution:

The corrected requirements include Typer 0.29.3
and its recorded external dependencies.

Rebuild the image and preserve pip check.

### Source file permission error

Previously observed error:

```text
PermissionError: [Errno 13] Permission denied:
'/app/web/webapp.py'
```

Cause:

The restricted container user could not read
the copied application source files.

Resolution:

The corrected Dockerfile provides source
read and directory traversal permissions.

```dockerfile
RUN useradd --create-home --uid 10001 appuser \
    && chmod -R a+rX /app/sdk /app/api /app/web
```

Do not remove non-root execution to bypass
the permission problem.

If the supplied dataset has restrictive file
permissions, inspect and correct its read
and directory traversal permissions locally.

The dataset remains mounted read-only inside
the application container.

### Missing native shared library

Previously observed error:

```text
ImportError: libexpat.so.1:
cannot open shared object file
```

Cause:

The minimal Linux base image lacked a native
shared library required during Rasterio import.

Resolution:

The corrected Dockerfile installs libexpat1.

```dockerfile
RUN apt-get update \
    && apt-get install -y --no-install-recommends libexpat1 \
    && rm -rf /var/lib/apt/lists/*
```

A build-time application import test detects
this class of failure before runtime.

### Broken STAC asset references

Previously observed problem:

The catalog contains asset references that
resolve to nonexistent Google Drive paths.

Cause:

Machine-specific filesystem references were
retained during dataset relocation.

Resolution:

Use the corrected deployment catalog with
relative asset references.

Ensure the complete data directory remains
intact when moving or extracting the release.

Do not move individual STAC documents without
preserving their relative asset relationships.

### Container starts and then exits

Inspect stopped containers:

```bash
docker compose ps -a
docker compose logs --tail=100 app
```

Identify the underlying exception before
rebuilding or changing dependencies.

### Port 8000 unavailable

Another application may already be using
the configured host port.

On macOS, inspect the port:

```bash
lsof -nP -iTCP:8000 -sTCP:LISTEN
```

If necessary, change the host-side port in
compose.yaml and use the corresponding local URL.

Preserve loopback-only binding for local operation.

### Starlette deprecation warning

The test suite emits a warning concerning
HTTPX use by the Starlette test client.

This warning did not prevent the five
automated tests from passing.

Dependency migration should be evaluated
and tested in a future release.

## 15. Security Configuration

The validated deployment uses:

- Non-root container execution.
- Read-only geospatial data mount.
- Host loopback-only port binding.
- Catalog-based asset resolution.
- Dependency validation.

The host port configuration is:

```yaml
ports:
  - "127.0.0.1:8000:8000"
```

The dataset volume configuration is:

```yaml
volumes:
  - ./data:/data:ro
```

The application does not currently implement
authentication, multi-tenant isolation or
production-grade access controls.

Do not expose the service directly to the
public internet without further security work.

## 16. Continuous Integration

The configured GitHub Actions workflow includes:

- Docker image build.
- Python dependency validation.
- Application import checks.
- Automated SDK and API tests.
- CLI verification.

The principal tests passed locally without
the real deployment dataset.

Remote GitHub Actions execution remains
to be verified after publication.

## 17. Stop and Restart

Stop the service:

```bash
docker compose down
```

Restart the existing deployment:

```bash
docker compose up -d --wait
```

Rebuild after source or dependency changes:

```bash
docker compose up -d --build --wait
```

Stopping the service does not remove the
source code, local dataset or built image.

Avoid unnecessary image and volume pruning.

## 18. Release Validation Evidence

The validation directory records evidence
from the tested local deployment.

It includes:

- Python runtime information.
- Python dependency checks.
- Container execution user.
- Docker image information.
- Container health status.
- Resource usage observations.
- API health response.
- E01 NDVI statistics.
- Automated test results.
- Original installed dependency snapshot.

These records support reproducibility
and technical review.

## 19. Deployment Boundaries

Version 0.1.0 has been validated as a
local research application.

The following remain unverified:

- Public cloud deployment.
- ARM64 container compatibility.
- Multi-user operation.
- Concurrent request capacity.
- Production security.
- Remote COG performance.
- Complete bit-for-bit build reproducibility.

The current deployment is intended for
research, engineering demonstration and
further software development.

