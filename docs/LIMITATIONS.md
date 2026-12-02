# UAV-GEOINT Scientific and Engineering Limitations

## 1. Scope

UAV-GEOINT v0.1.0 is a functional research and
engineering prototype.

The project demonstrates the integration of UAV
photogrammetry, remote sensing, machine learning,
geospatial data engineering and software deployment.

It is not a production-certified agricultural
decision-support system.

## 2. Dataset Limitations

- All completed experiments originate from the
  same UAV acquisition campaign.
- Only one geographical study area was investigated.
- No independent temporal monitoring sequence
  was evaluated.
- The complete 735-capture dataset was not
  reconstructed.
- The project did not conduct its own UAV
  acquisition campaign.

Consequently, the findings cannot automatically
be generalized to different sensors, geographical
locations, seasons or flight conditions.

## 3. Photogrammetric Limitations

The reconstructed products have approximately
five-centimeter pixel spacing.

Spatial resolution must not be confused with
absolute positional accuracy.

No independent ground control or checkpoint
survey was used to quantify:

- Horizontal positional error.
- Vertical positional error.
- Absolute georeferencing accuracy.
- Survey-grade measurement reliability.

The products should not be treated as independently
validated survey measurements.

## 4. Radiometric Limitations

Camera-based radiometric calibration was applied
during photogrammetric processing.

However:

- Independent field reflectance measurements
  were unavailable.
- Absolute reflectance accuracy was not established.
- Illumination-related effects may remain.
- Spectral values outside expected physical
  ranges were observed.

The spectral indices provide useful spectral
information but are not direct measurements
of physiological crop conditions.

## 5. Agricultural Interpretation

NDVI, NDRE and related indices may respond to
multiple interacting environmental and biological
factors.

The present experiments do not independently
establish:

- Crop disease detection.
- Nitrogen concentration.
- Water stress.
- Biomass.
- Crop yield.
- Fertilizer requirements.
- Irrigation requirements.

Operational agricultural recommendations require
additional field observations and agronomic
validation.

## 6. Structural Analysis Limitations

The E01 DSM and DTM were highly similar.

Their difference therefore has uncertain
physical interpretation as vegetation height.

The signed normalized surface-height product
was retained for exploratory structural analysis.

No independent canopy-height measurements
were available.

The structural features should not be presented
as validated physical crop-height measurements.

## 7. Reference Annotation Limitations

The machine-learning reference dataset contains
37 visually interpreted polygons.

The reference classes were preferentially
selected from visually distinguishable areas.

The dataset therefore may underrepresent:

- Mixed vegetation and soil pixels.
- Ambiguous class boundaries.
- Difficult illumination conditions.
- Intermediate vegetation densities.
- Spatially heterogeneous surfaces.

Reference labels were not independently
verified through field observations.

## 8. Machine Learning Evaluation

The selected spectral model achieved a
test macro-F1 score of 1.000 on the
held-out image-derived reference samples.

This does not establish:

- Perfect classification of the complete scene.
- Independent field accuracy.
- Generalization to unseen agricultural fields.
- Generalization across different acquisition dates.
- Robustness to different sensor systems.

Spatial partitioning reduces certain forms
of information leakage but does not eliminate
all spatial dependence.

Reference pixels within polygons should not
be treated as independent observations.

## 9. Feature Importance

Random Forest impurity-based importance
describes predictor usage within the
trained model.

Correlated predictors can influence the
distribution of importance values.

The importance results do not establish
causal relationships or universal physical
feature significance.

The observed lack of structural improvement
is specific to the evaluated dataset,
reference samples and model configurations.

## 10. Classification Uncertainty

Vegetation coverage estimates represent
model predictions.

Random Forest model-vote values are not
independently calibrated probabilities.

Spatial disagreement between models
identifies differences in predictions but
does not determine which prediction is
correct in unlabelled areas.

## 11. Computational Benchmark Limitations

Three photogrammetric workloads were completed.

The measured processing times describe
specific experimental conditions.

The experiments do not establish a
general computational scaling law.

Sampled process-tree resident memory may
count shared memory multiple times.

Periodic resource monitoring may miss
short-duration peaks.

The local Docker resource observations
are individual measurements rather than
controlled performance benchmarks.

## 12. Geospatial Data Infrastructure

The application uses Cloud Optimized
GeoTIFFs and a static STAC catalog.

Current limitations include:

- Local filesystem storage.
- No deployed STAC API service.
- No independently tested object-storage integration.
- No remote HTTP range-request benchmark.
- No distributed geospatial processing.

The use of cloud-native formats does not
by itself establish a deployed cloud platform.

## 13. Software Integration Limitations

The complete scientific processing workflow
has not been migrated into the application.

The current deployed software consumes
previously generated geospatial products.

The application does not currently provide:

- Raw UAV image upload.
- Automated photogrammetric reconstruction.
- Background scientific processing jobs.
- Integrated Random Forest training.
- Automated classification of new sites.
- Multi-date change detection.
- Automated agricultural recommendations.

## 14. UAV Systems Engineering Boundaries

The project focuses on downstream UAV-derived
geospatial intelligence.

It does not implement:

- Aircraft mechanical design.
- Flight-controller development.
- Embedded firmware.
- Autonomous navigation.
- Sensor fusion for aircraft state estimation.
- Mission execution.
- Real-time aircraft communication.

These are distinct engineering domains
that may be integrated in future projects.

## 15. Frontend Limitations

The initial web application has limitations
in display scaling, visualization and layout.

Display adjustments can alter the visual
appearance of raster products.

Visualization colors must not be interpreted
as quantitative scientific measurements
without appropriate scales and legends.

The frontend depends on externally hosted
Leaflet resources.

Complete offline operation has not been
established.

## 16. Security and Operational Limitations

The current deployment implements:

- Non-root container execution.
- Read-only geospatial data mounting.
- Loopback-only host exposure.
- Catalog-based asset access.

However, it does not implement:

- Authentication.
- Authorization roles.
- Multi-tenant isolation.
- Production rate limiting.
- Comprehensive security monitoring.
- Independently audited security controls.

The application should not be exposed
directly to the public internet in its
current configuration.

## 17. Software Reproducibility

The validated release uses pinned Python
dependency versions and containerized
execution.

Complete bit-for-bit build reproducibility
has not been established.

Remaining variables include:

- Base image digest.
- Operating-system package versions.
- Python package artifact hashes.
- SDK build dependencies.
- Host architecture differences.

A non-blocking Starlette test-client
deprecation warning remains.

The original research notebooks also
require synchronization with the final
deployment corrections.

## 18. Testing Limitations

The automated SDK and API suite contains
five passing tests.

The local application was successfully
deployed on an Intel MacBook Air.

The five tested E01 NDVI statistics
remained numerically consistent.

These results do not establish:

- Comprehensive software test coverage.
- ARM64 compatibility.
- Cross-platform compatibility.
- Production concurrency capacity.
- Long-duration operational reliability.
- Public cloud deployment reliability.

Remote GitHub Actions CI passed on commit `8fed871` in 54 seconds.

## 19. Recommended Future Validation

### Scientific Validation

- Independent ground control and checkpoints.
- Field reflectance measurements.
- Independent vegetation and soil observations.
- Direct canopy-height measurements.
- Multi-site and multi-date experiments.
- Independent model validation.
- Probability calibration and uncertainty analysis.

### Engineering Validation

- Automated data ingestion tests.
- Expanded software test coverage.
- Integration and regression testing.
- Cross-platform container testing.
- Remote object-storage benchmarks.
- Load and concurrency testing.
- Authentication and security evaluation.

## 20. Appropriate Interpretation

UAV-GEOINT demonstrates a working connection
between UAV-derived scientific products and
deployable geospatial information services.

Its findings support further research and
engineering development.

Operational scientific, agricultural and
commercial claims require additional
independent validation.
