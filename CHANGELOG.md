# Changelog

## [Unreleased]

### Added

- Six optimized application demonstration screenshots.
- Dedicated scientific and technical demonstration gallery.
- README project highlights and application preview.
- Live GitHub Actions and release badges.
- Explicit licensing terms for demonstration screenshots.

### Verified

- Public source-only GitHub publication.
- Successful remote GitHub Actions CI on commit `8fed871`.
- Annotated version tag `v0.1.0`.
- Independent archive deployment validation.

### Distribution

- Original v0.1.0 release artifacts remain unchanged.
- Demonstration screenshots are authorized for distribution.
- Processed raster dataset and prebuilt container image
  redistribution remain deferred.


All notable changes to UAV-GEOINT are documented
in this file.

## [0.1.0] - First Validated Local Release

### Scientific Processing

- Integrated multispectral UAV dataset preparation.
- Completed three OpenDroneMap reconstruction experiments.
- Generated multispectral orthomosaics, DSMs and DTMs.
- Implemented six spectral indices.
- Developed structural feature extraction.
- Constructed a sixteen-feature geospatial dataset.
- Created visually interpreted QGIS reference polygons.
- Evaluated four Random Forest feature configurations.
- Compared spatial classification disagreement.
- Recorded photogrammetric computational scaling results.

### Geospatial Data Engineering

- Generated and validated 34 Cloud Optimized GeoTIFFs.
- Organized three experimental datasets using STAC.
- Implemented portable relative asset references.
- Preserved raster values, masks and spatial referencing.
- Evaluated local window-based raster access.

### Python SDK

- Created the uav-geoint Python package.
- Implemented catalog discovery.
- Implemented raster metadata and statistical operations.
- Implemented spectral index computation.
- Implemented COG-related utilities.
- Added a command-line interface.
- Added automated SDK tests.

### REST API

- Implemented a FastAPI backend.
- Added health and experiment discovery endpoints.
- Added raster asset inventory.
- Added raster metadata and statistics.
- Added raster preview generation.
- Added XYZ map tile delivery.
- Added automated backend tests.

### Web Application

- Implemented a Leaflet-based interactive interface.
- Added experiment and raster selection.
- Added map navigation and display adjustments.
- Added raster metadata presentation.
- Added statistical summaries.

### Deployment

- Consolidated the SDK, backend and frontend.
- Added Docker and Docker Compose configuration.
- Configured read-only dataset mounting.
- Configured non-root container execution.
- Restricted host access to the loopback interface.
- Added container health monitoring.
- Added build-time application import verification.
- Captured the validated Python dependency environment.
- Validated local deployment on Linux AMD64
  using an Intel MacBook Air host.

### Deployment Corrections

- Replaced the failed Colab virtual environment
  creation procedure with virtualenv.
- Corrected machine-dependent STAC asset references.
- Added the missing Typer dependency.
- Corrected non-root source file permissions.
- Added the native libexpat1 system dependency.
- Added pinned external Python dependency versions.
- Removed the SDK's machine-specific installation
  reference from the external dependency lock.

### Validation

- Passed five automated SDK and API tests.
- Passed dataset-independent container tests.
- Verified CLI availability.
- Verified non-root execution.
- Verified healthy local container startup.
- Verified the inventory of 34 geospatial assets.
- Verified five E01 NDVI statistical consistency checks.

### Documentation

- Created the main project README.
- Documented system architecture.
- Documented scientific methodology.
- Documented experimental results.
- Documented dataset provenance.
- Documented deployment and troubleshooting.
- Documented scientific and engineering limitations.

### Known Limitations

- No independently validated absolute positional accuracy.
- No independent field classification reference dataset.
- No established cross-site model generalization.
- No automated raw UAV image processing service.
- No authentication or multi-user management.
- No validated public cloud deployment.
- No production performance benchmark.
- No complete bit-for-bit build reproducibility.
- Non-blocking Starlette test-client deprecation warning.

### Pending Release Tasks

- Final software licensing and citation metadata.
- Final dataset redistribution review.
- Research notebook synchronization.
- Updated release integrity manifest.
- Corrected deployment archive.
- Public GitHub publication.
- Remote continuous integration verification.

## Future Development

Potential future versions may introduce:

- Automated UAV image ingestion.
- Background photogrammetric processing.
- Expanded scientific processing modules.
- Multi-date and multi-site monitoring.
- Improved scientific visualization.
- Remote object-storage integration.
- Expanded automated testing.
- Authentication and authorization.

These items represent proposed development directions,
not implemented features or committed release dates.
