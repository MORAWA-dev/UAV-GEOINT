# UAV-GEOINT Experimental Results

## 1. Overview

This document presents the quantitative results obtained
during the development and validation of UAV-GEOINT v0.1.0.

The results cover:

- Photogrammetric reconstruction.
- Computational scaling.
- Multispectral analysis.
- Structural analysis.
- Geospatial feature engineering.
- Machine learning classification.
- Cloud-native geospatial product generation.
- Software engineering and deployment validation.

The experiments use subsets of the same UAV acquisition.
They do not represent independent temporal observations
or independent study sites.

## 2. Photogrammetric Reconstruction

Three experiments were successfully completed.

| Metric | E01 | E02 | E03 |
|---|---:|---:|---:|
| Capture groups | 24 | 100 | 250 |
| Image files | 144 | 600 | 1500 |
| Reconstruction time (min) | 15.50 | 29.26 | 65.57 |
| Orthomosaic width | 778 | 1313 | 1902 |
| Orthomosaic height | 720 | 1314 | 2368 |
| Valid orthomosaic pixels | 370331 | 1111788 | 2476359 |
| Mapped area (m2) | 924.97 | 2777.91 | 6188.76 |
| Nominal pixel size (cm) | 5 | 5 | 5 |
| CRS | EPSG:32632 | EPSG:32632 | EPSG:32632 |

All completed experiments generated orthomosaics,
digital surface models and digital terrain models.

Mapped area was calculated from valid orthomosaic
pixel counts and raster pixel area.

The complete 735-capture dataset was not reconstructed
as part of the reported experiments.

## 3. Computational Scaling

Relative to E01, E03 processed approximately 10.42 times
as many capture groups.

Its reconstruction runtime was approximately 4.23 times
greater and its mapped coverage approximately 6.69 times
larger.

These ratios describe the observed workloads only.

### Resource Monitoring

| Metric | E02 | E03 |
|---|---:|---:|
| Peak sampled process-tree RSS (GiB) | 10.62 | 12.10 |
| Mean sampled process-tree RSS (GiB) | 5.81 | 5.78 |
| Minimum available memory (GiB) | 18.27 | 21.86 |
| Peak additional disk usage (GiB) | 7.22 | 17.25 |
| Monitoring samples | 351 | 785 |
| Sampling interval (seconds) | 5 | 5 |

Process-tree RSS measurements may count shared
memory more than once.

Periodic monitoring may miss short-duration peaks.

The observations are not controlled hardware benchmarks
and should not be interpreted as universal hardware
requirements.

## 4. Multispectral Analysis

Six spectral indices were generated for E01:

- NDVI.
- NDRE.
- GNDVI.
- SAVI.
- EVI2.
- NGRDI.

### E01 NDVI Distribution

| Statistic | Value |
|---|---:|
| Valid pixels | 370323 |
| Mean | 0.5793337336712701 |
| Median | 0.57172 |
| Minimum | -0.9820356965065002 |
| Maximum | 0.9989390969276428 |
| Standard deviation | 0.24529423823667335 |

The NDVI distribution indicates substantial spectral
variability within the reconstructed study area.

These values are vegetation-related spectral indicators,
not independently validated physiological measurements.

### NDVI Across Experiments

| Experiment | Valid NDVI pixels | Mean NDVI | Median NDVI |
|---|---:|---:|---:|
| E01 | 370323 | 0.57933 | 0.57172 |
| E02 | 1111573 | 0.64983 | 0.70853 |
| E03 | 2475907 | 0.67786 | 0.76206 |

The differences reflect changes in spatial coverage
and the included surface conditions.

They do not establish vegetation growth or temporal
changes because all experiments originate from
the same acquisition.

## 5. Structural Analysis

Structural features were derived from reconstructed
surface and estimated terrain elevations.

The E01 native signed normalized surface height
distribution included the following observations:

| Statistic | Approximate value |
|---|---:|
| Mean | 0.0055 m |
| 98th percentile | 0.0278 m |
| Maximum | 0.1918 m |

The DSM and DTM were very similar.

This limits confidence in interpreting their difference
as actual vegetation height.

No independent crop-height measurements were available.

The structural products are retained as exploratory
reconstruction-derived features rather than validated
canopy-height measurements.

## 6. Feature Engineering

Sixteen predictors were combined on a common spatial
support.

| Feature Group | Predictors |
|---|---:|
| Narrow spectral bands | 5 |
| Spectral indices | 6 |
| DSM-derived features | 3 |
| nDSM-derived features | 2 |
| Total | 16 |

### Spatial Support

| Metric | Value |
|---|---:|
| Valid orthomosaic pixels | 370331 |
| Structural support pixels | 362509 |
| Final common feature pixels | 362491 |
| Common feature coverage | 97.883% |
| Common feature area | Approximately 905.39 m2 |

The common support ensures that the model
configurations can be compared over the same
prediction domain.

## 7. Reference Dataset

The reference dataset contains 37 manually interpreted
polygons.

| Class | Polygons |
|---|---:|
| Vegetation | 22 |
| Exposed soil | 15 |
| Total | 37 |

The polygons contributed 4712 reference pixels.

| Partition | Vegetation | Soil | Total |
|---|---:|---:|---:|
| Training | 469 | 2139 | 2608 |
| Validation | 224 | 744 | 968 |
| Testing | 299 | 837 | 1136 |
| Total | 992 | 3720 | 4712 |

The reference data were visually interpreted rather
than independently measured in the field.

The reference pixels are spatially correlated and
should not be treated as 4712 independent observations.

## 8. Random Forest Classification

Four feature configurations were compared.

### Reference-Based Performance

| Model | Predictors | Validation Macro-F1 | Test Macro-F1 |
|---|---:|---:|---:|
| M01 | 4 | 0.9897 | 0.9850 |
| M02 | 11 | 1.0000 | 1.0000 |
| M03 | 14 | 1.0000 | 1.0000 |
| M04 | 16 | 1.0000 | 1.0000 |

The RGB-based M01 configuration incorrectly classified
13 vegetation test pixels as exposed soil.

The three configurations containing the full spectral
predictor group correctly classified the selected
reference test pixels.

M02 was selected because it achieved equivalent
validation performance with fewer predictors than
M03 and M04.

### Interpretation

The results support the usefulness of the multispectral
predictor group for discrimination within the selected
reference dataset.

No additional reference-score improvement was observed
from including the structural feature groups.

The high scores may partly reflect the use of visually
distinct reference polygons and spatially related
observations.

They do not establish complete scene accuracy,
independent field accuracy or generalization.

## 9. Full-Scene Classification

The four models produced the following vegetation
coverage estimates on their common spatial support.

| Model | Vegetation Pixels | Vegetation Coverage | Vegetation Area (m2) |
|---|---:|---:|---:|
| M01 | 163302 | 45.050% | 407.877 |
| M02 | 168090 | 46.371% | 419.835 |
| M03 | 168660 | 46.528% | 421.259 |
| M04 | 168694 | 46.537% | 421.344 |

These values are model predictions rather than
independent measurements of actual vegetation area.

The selected M02 model predicts vegetation over
approximately 46.37 percent of the common feature
support.

## 10. Spatial Classification Disagreement

Reference-based performance alone does not fully
describe spatial classification behavior.

Pairwise disagreement was evaluated over the common
prediction support.

| Comparison | Disagreement Pixels | Disagreement (%) | Area (m2) |
|---|---:|---:|---:|
| M01 vs M02 | 24976 | 6.8901 | 62.3821 |
| M02 vs M03 | 2634 | 0.7266 | 6.5789 |
| M02 vs M04 | 3074 | 0.8480 | 7.6779 |
| M03 vs M04 | 1378 | 0.3801 | 3.4418 |

The largest observed disagreement occurred between
the RGB-based model and the full spectral model.

The structural models produced comparatively small
changes in full-scene predictions.

The disagreement analysis cannot establish which
model is correct in unlabelled areas.

## 11. Selected Model Feature Importance

The M02 Random Forest model produced the following
impurity-based feature importance values.

| Feature | Importance |
|---|---:|
| NDVI | 0.252856 |
| GNDVI | 0.239897 |
| NGRDI | 0.179499 |
| NDRE | 0.128030 |
| SAVI | 0.089317 |
| EVI2 | 0.066283 |
| Red | 0.025967 |
| NIR | 0.012053 |
| Blue | 0.004466 |
| Green | 0.000859 |
| Red Edge | 0.000772 |

The six spectral indices collectively account for
approximately 95.59 percent of the recorded
impurity-based importance.

This does not establish that the original spectral
bands are physically unimportant.

The indices are derived from those bands, and
correlations among predictors influence impurity-based
importance estimates.

No causal interpretation is assigned to these values.

## 12. Cloud-Native Geospatial Products

Thirty-four raster assets were converted to
Cloud Optimized GeoTIFFs and organized into a
portable STAC catalog.

| Experiment | COG Assets |
|---|---:|
| E01 | 28 |
| E02 | 3 |
| E03 | 3 |
| Total | 34 |

The conversion validation considered raster values,
masks, spatial referencing and band metadata.

### Storage Measurements

| Experiment | Source Size (MiB) | COG Size (MiB) | Size Ratio |
|---|---:|---:|---:|
| E01 | 49.67 | 63.70 | 1.282 |
| E02 | 27.57 | 37.11 | 1.346 |
| E03 | 61.20 | 82.85 | 1.353 |
| Total | 138.46 | 183.65 | 1.326 |

The COG representation introduced approximately
32.64 percent additional storage overhead.

This reflects the selected internal organization,
compression and overview configuration.

COG is primarily an access-optimized format and
does not necessarily minimize total file size.

### Window-Based Access

A single E03 RGB window of 256 by 256 pixels was
read in approximately 0.0247 seconds in the
research environment.

The window represents approximately 1.46 percent
of the E03 raster grid.

This is a single local Drive-mounted access
observation, not a remote HTTP range-request
benchmark or a representative latency distribution.

## 13. Software Engineering Results

The scientific products were integrated into
a modular software architecture.

| Component | Result |
|---|---|
| Python SDK | Implemented |
| CLI command groups | 4 |
| REST API paths | 7 |
| Interactive web application | Implemented |
| COG assets | 34 |
| STAC Items | 3 |
| Automated SDK and API tests | 5 passed |
| Dataset-independent container tests | Passed |
| Docker deployment | Passed |
| Remote GitHub Actions execution | Passed (54 s, commit `8fed871`) |

The software serves previously computed scientific
products.

The complete research processing pipeline has not
been migrated into the deployed application.

## 14. Local Docker Deployment

The application was successfully executed on an
Intel MacBook Air with 8 GB RAM.

### Initial Validated Deployment Measurements

| Metric | Observed Value |
|---|---|
| Runtime | Python 3.13.18 |
| Architecture | Linux AMD64 |
| Execution user | appuser |
| User ID | 10001 |
| Allocated Docker memory | Approximately 3.82 GiB |
| Sampled container memory | 474.8 MiB |
| Sampled CPU utilization | 0.46% |
| Docker image size | 524 MB |
| Available geospatial assets | 34 |
| Container health | Healthy |

These measurements describe the initial validated
deployment.

They do not establish peak memory consumption,
maximum throughput or production capacity.

### Consolidated Release Validation

The consolidated release uses 58 pinned external
dependency entries and installs the UAV-GEOINT SDK
separately from its local source.

The final dataset-independent test run returned:

```text
5 passed, 1 warning in 3.79s
```

The warning concerns deprecated HTTPX use by
the Starlette test client.

The warning did not prevent successful execution.

## 15. Cross-Environment Numerical Consistency

E01 NDVI statistics were compared between the
research environment and the local Docker deployment.

| Statistic | Reference | Docker | Result |
|---|---:|---:|---|
| Valid pixels | 370323 | 370323 | PASS |
| Mean | 0.5793337336712701 | 0.5793337336712701 | PASS |
| Minimum | -0.9820356965065002 | -0.9820356965065002 | PASS |
| Maximum | 0.9989390969276428 | 0.9989390969276428 | PASS |
| Standard deviation | 0.24529423823667335 | 0.24529423823667335 | PASS |

All five numerical consistency checks passed.

This establishes preservation of the tested
statistics across the evaluated computing
environments.

It does not independently validate radiometric
accuracy or positional accuracy.

## 16. Principal Findings

1. Multispectral UAV imagery was successfully
   reconstructed into high-resolution geospatial
   raster products.

2. Spectral predictors improved vegetation and
   exposed soil discrimination on the selected
   reference samples.

3. Structural features did not improve the observed
   reference classification scores.

4. Models with equivalent reference scores still
   exhibited spatial differences in predicted maps.

5. COG and STAC enabled standardized organization
   and portable access to scientific products.

6. The application operated successfully on a
   resource-constrained personal computer.

7. The tested NDVI statistics remained numerically
   consistent across computing environments.

## 17. Scientific and Engineering Limitations

The results do not establish:

- Absolute geospatial positional accuracy.
- Independent radiometric accuracy.
- Validated physical crop-height estimates.
- Field-validated thematic accuracy.
- Generalization to independent agricultural sites.
- Temporal vegetation change.
- Production application throughput.
- Public cloud deployment reliability.
- Complete bit-for-bit software reproducibility.

Further independent observations and systematic
validation are required before operational
recommendations can be derived.

## 18. Conclusion

UAV-GEOINT demonstrates an integrated research
and engineering workflow connecting multispectral
UAV photogrammetry, scientific feature extraction,
machine learning, standardized geospatial data
and interactive software delivery.

The first release establishes a validated local
research prototype and a foundation for further
scientific investigation and application development.
