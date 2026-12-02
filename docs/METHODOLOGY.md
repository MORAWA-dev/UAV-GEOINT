# UAV-GEOINT Scientific Methodology

## 1. Research Objectives

The scientific workflow investigates the extraction of
spectral, structural and thematic information from
multispectral UAV imagery.

The principal research questions are:

1. Can multispectral UAV imagery be reconstructed into
   usable high-resolution geospatial products?

2. How do spectral and structural predictors contribute
   to vegetation and exposed soil classification?

3. How do computational requirements change with
   increasing photogrammetric dataset size?

4. Can scientific products be standardized and delivered
   through portable geospatial software infrastructure?

## 2. Study Dataset

The experiments use the publicly available Buergewald
multispectral UAV dataset acquired near Juelich, Germany,
on 7 March 2024.

The imagery was acquired using a MicaSense RedEdge-P
multispectral imaging system.

The project uses existing observations rather than a
newly conducted UAV acquisition campaign.

### Spectral Characteristics

| Channel | Central Wavelength |
|---|---:|
| Blue | 475 nm |
| Green | 560 nm |
| Red | 668 nm |
| Red Edge | 717 nm |
| Near Infrared | 842 nm |
| Panchromatic | Approximately 634.5 nm |

Each complete capture group contains six image files.

The narrow spectral bands have native image dimensions
of 1456 by 1088 pixels.

The panchromatic images have native dimensions of
2464 by 2056 pixels.

## 3. Experimental Design

Three photogrammetric experiments were completed.

| Experiment | Capture Groups | Image Files |
|---|---:|---:|
| E01 | 24 | 144 |
| E02 | 100 | 600 |
| E03 | 250 | 1500 |

E02 and E03 were selected spatially around the E01
study area using capture-position metadata.

The larger experiments represent increased spatial
coverage of the same acquisition.

They do not constitute independent acquisition dates,
independent study sites or temporal monitoring observations.

E01 is the principal scientific feature-engineering
and machine-learning experiment.

E02 and E03 primarily support computational scaling
and geospatial reconstruction analysis.

## 4. Photogrammetric Reconstruction

OpenDroneMap was used to process overlapping UAV images.

The photogrammetric workflow conceptually includes:

- Image feature detection.
- Feature correspondence estimation.
- Structure from Motion.
- Camera pose estimation and bundle adjustment.
- Dense reconstruction.
- Georeferenced raster generation.

The principal reconstruction products were:

- Multispectral orthomosaic.
- Digital Surface Model (DSM).
- Digital Terrain Model (DTM).

### Processing Configuration

The completed experiments used the following principal
OpenDroneMap options:

```text
--feature-quality high
--pc-quality medium
--max-concurrency 6
--radiometric-calibration camera
--orthophoto-resolution 5
--dem-resolution 5
--dsm
--dtm
--no-gpu
```

The requested orthophoto and elevation model resolution
was five centimeters.

The actual output pixel sizes were obtained from
the raster affine transformations.

The reconstructed products use EPSG:32632,
WGS 84 / UTM zone 32N.

No independent ground control point or checkpoint
survey was available for absolute positional
accuracy assessment.

Requested spatial resolution must not be interpreted
as independently validated positional accuracy.

## 5. Radiometric Processing

Camera-based radiometric calibration was enabled
during OpenDroneMap reconstruction.

The spectral outputs were treated as camera-calibrated
reflectance-related products.

Independent field reflectance validation was not
performed.

Negative calibrated values were excluded from the
relevant spectral calculations.

Values greater than one were not automatically clipped
in the primary analysis. Their influence was considered
during sensitivity assessment.

The panchromatic band was not used as one of the
five narrow-band spectral predictors.

## 6. Spectral Feature Extraction

Five calibrated spectral bands were retained:

- Blue.
- Green.
- Red.
- Near Infrared.
- Red Edge.

Six spectral indices were computed.

### Normalized Difference Vegetation Index

NDVI = (NIR - Red) / (NIR + Red)

NDVI describes the contrast between near-infrared
and red spectral responses.

### Normalized Difference Red Edge Index

NDRE = (NIR - RedEdge) / (NIR + RedEdge)

NDRE provides information about vegetation
spectral responses in the red-edge region.

### Green Normalized Difference Vegetation Index

GNDVI = (NIR - Green) / (NIR + Green)

### Soil Adjusted Vegetation Index

SAVI = (1 + L) * (NIR - Red) / (NIR + Red + L)

SAVI introduces a soil adjustment parameter L.

The specific implementation parameters are defined
in the scientific processing code.

### Two-Band Enhanced Vegetation Index

EVI2 = 2.5 * (NIR - Red) / (NIR + 2.4 * Red + 1)

### Normalized Green Red Difference Index

NGRDI = (Green - Red) / (Green + Red)

### Numerical Considerations

Spectral calculations considered:

- Valid raster support.
- Finite numerical values.
- Invalid spectral inputs.
- Division by zero or invalid denominators.
- Raster NoData handling.

The five spectral bands and six derived indices
constitute eleven spectral predictors.

These indices are spectral proxies rather than
direct measurements of crop health, nitrogen
concentration or physiological stress.

## 7. Structural Feature Extraction

Structural information was derived from the DSM
and estimated DTM.

### Digital Surface Model

The DSM represents reconstructed surface elevations,
including visible vegetation and other surface features.

### Digital Terrain Model

The DTM represents an estimated underlying terrain
surface derived through terrain filtering.

### Signed Normalized Surface Height

nDSM = DSM - DTM

Signed differences were retained to preserve
information about reconstruction and filtering behavior.

Negative differences were not automatically interpreted
as physically meaningful negative vegetation heights.

The DSM and DTM were very similar in the E01 experiment.

Consequently, the derived nDSM was not treated as
independently validated crop height.

### Structural Predictors

Five structural predictors were included in the
classification feature stack:

1. DSM slope.
2. DSM local elevation standard deviation.
3. DSM detrended surface roughness.
4. Signed normalized surface height.
5. Local normalized surface-height standard deviation.

Additional elevation and terrain products were retained
for geospatial exploration.

## 8. Raster Alignment and Feature Engineering

Spatial alignment was established before combining
the spectral and structural products.

The processing considered:

- Coordinate reference systems.
- Pixel resolution.
- Raster dimensions.
- Affine transformations.
- Common spatial extent.
- Valid-data masks.
- NoData semantics.

Valid zero values were preserved rather than
automatically interpreted as missing observations.

The final E01 feature stack contained sixteen
predictors.

| Feature Group | Predictor Count |
|---|---:|
| Narrow spectral bands | 5 |
| Spectral indices | 6 |
| DSM-derived predictors | 3 |
| nDSM-derived predictors | 2 |
| Total | 16 |

A common feature support was established for
comparative machine-learning experiments.

The final common support contained 362491 pixels,
representing approximately 97.88 percent of the
original valid orthomosaic footprint.

## 9. Reference Annotation

Reference polygons were manually interpreted using QGIS
and the reconstructed imagery.

Two thematic classes were defined:

- Vegetation.
- Exposed soil.

A total of 37 reference polygons were produced:

- 22 vegetation polygons.
- 15 exposed soil polygons.

The annotations preferentially represented visually
interpretable class examples.

They are image-derived reference labels, not
independent field observations.

## 10. Spatial Partitioning

Reference samples were divided into spatially
separated training, validation and testing partitions.

A 20-pixel separation buffer was used in the
horizontal partitioning strategy.

The partitioning reduces some forms of spatial
information leakage compared with an unrestricted
random pixel split.

It does not guarantee complete spatial independence
or cross-site generalization.

### Reference Pixel Inventory

| Partition | Vegetation | Soil | Total |
|---|---:|---:|---:|
| Training | 469 | 2139 | 2608 |
| Validation | 224 | 744 | 968 |
| Testing | 299 | 837 | 1136 |
| Total | 992 | 3720 | 4712 |

## 11. Random Forest Classification

Random Forest classification was used to investigate
vegetation and exposed soil discrimination.

Four feature configurations were compared.

| Model | Feature Configuration | Features |
|---|---|---:|
| M01 | RGB and NGRDI | 4 |
| M02 | All spectral predictors | 11 |
| M03 | Spectral and DSM predictors | 14 |
| M04 | Spectral, DSM and nDSM predictors | 16 |

The experiment investigates whether the addition
of spectral and structural feature groups improves
classification performance.

A common valid-pixel support was maintained to
enable meaningful comparisons between model outputs.

## 12. Classification Evaluation

Model evaluation considered:

- Confusion matrices.
- Class-specific performance.
- Macro-averaged F1 scores.
- Validation performance.
- Held-out reference test performance.
- Spatial disagreement between classification maps.
- Predicted vegetation coverage.

Macro-F1 assigns equal weight to class-specific
F1 scores regardless of the number of samples
in each class.

The validation partition was used for model selection.

M02 was selected as the simplest configuration
among models with equivalent validation performance.

The test reference data were used to assess
held-out performance within the study area.

Perfect scores on selected reference samples
do not establish perfect classification of the
complete agricultural scene.

## 13. Feature Importance

Random Forest impurity-based feature importance
was examined for the selected spectral model.

The feature importance values describe how the
trained model used predictors in its decision trees.

Correlated spectral indices may influence the
distribution of importance values.

These values should not be interpreted as causal
relationships or universal measures of physical
importance.

## 14. Spatial Disagreement Analysis

Classification maps were compared on their
common spatial support.

Disagreement was quantified through:

- Number of differently classified pixels.
- Percentage of common spatial support.
- Corresponding mapped area.

The analysis complements reference-based
classification scores by identifying differences
in full-scene predictions.

Models with similar reference scores may still
produce different spatial classification maps.

## 15. Computational Scaling

The photogrammetric experiments investigated
increasing numbers of capture groups.

Recorded metrics included:

- Reconstruction wall-clock time.
- Number of image files.
- Output raster dimensions.
- Valid orthomosaic coverage.
- Sampled process-tree memory consumption.
- Additional disk usage.

Memory observations for E02 and E03 were
sampled periodically.

Summed process-tree resident memory may count
shared memory more than once.

Periodic sampling may miss short-lived peaks.

The experiments represent specific workloads
in the research environment rather than a
general computational complexity study.

## 16. Cloud-Native Product Standardization

Selected scientific raster products were converted
to Cloud Optimized GeoTIFFs.

The conversion used:

- Internal tiling.
- DEFLATE compression.
- Overview generation.
- Preserved raster spatial referencing.
- Preserved base-resolution data and masks.

Thirty-four raster assets were validated and
organized into three STAC Items.

Relative catalog asset references were used
for deployment portability.

Local window-based raster access was evaluated.

Remote HTTP range-request performance was not
independently benchmarked.

## 17. Cross-Environment Numerical Verification

The E01 NDVI statistics were evaluated in the
original scientific computing environment and
the local Docker application.

The following metrics were compared:

- Valid pixel count.
- Mean.
- Minimum.
- Maximum.
- Standard deviation.

All five comparisons passed the specified
numerical consistency checks.

This establishes preservation of the tested
scientific statistics across deployment
environments.

It does not constitute independent validation
of radiometric or geospatial accuracy.

## 18. Reproducibility and Scientific Boundaries

The research workflow records dataset revisions,
processing configurations, feature definitions,
experimental results and software environments.

The project distinguishes:

- Computational reproducibility.
- Numerical consistency.
- Reference-based classification performance.
- Absolute scientific accuracy.
- Generalization to independent observations.

These concepts are related but are not interchangeable.

Further field measurements, independent acquisition
campaigns and external validation are required
before operational agricultural recommendations
can be established.

