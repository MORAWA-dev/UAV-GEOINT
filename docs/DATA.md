# UAV-GEOINT Data Documentation

## 1. Dataset Provenance

UAV-GEOINT uses the publicly available Buergewald
multispectral UAV dataset.

The original observations were acquired near Juelich,
Germany, on 7 March 2024.

UAV-GEOINT did not conduct the original flight campaign.

The project uses existing observations for scientific
processing, computational experiments and software
engineering research.

## 2. Upstream Data Sources

### Original Dataset

Repository:

https://github.com/idt-fhac/odm_data_buergewald

Recorded source revision:

ad8087dccfacd03ef3676e38358c22c04eece8f2

### Reduced Dataset

Repository:

https://github.com/OpenDroneMap/odm_data_buergewald

Recorded source revision:

003780e8881269c5f638a9dcb468d4ee13d2fbd8

The reduced dataset was used for the initial
photogrammetric experiment.

The larger experiments used spatial subsets
of the original dataset.

## 3. Dataset License

The upstream repositories identify the dataset license
as CC0 1.0 Universal.

License reference:

https://creativecommons.org/publicdomain/zero/1.0/

The original imagery is not claimed as an original
UAV-GEOINT acquisition.

The upstream dataset providers are acknowledged
for making the observations publicly available.

The original data license is distinct from the
UAV-GEOINT software license.

Third-party software, derived products and any
additional externally sourced material must be
considered separately when preparing a public release.

## 4. Sensor Characteristics

The imagery was acquired using a MicaSense
RedEdge-P multispectral imaging system.

The sensor provides five narrow spectral bands
and one panchromatic band.

### Raw Image Channel Organization

| Filename suffix | Channel | Central wavelength |
|---|---|---:|
| _1 | Blue | 475 nm |
| _2 | Green | 560 nm |
| _3 | Red | 668 nm |
| _4 | Near Infrared | 842 nm |
| _5 | Red Edge | 717 nm |
| _6 | Panchromatic | Approximately 634.5 nm |

### Native Image Dimensions

| Image Type | Width | Height |
|---|---:|---:|
| Narrow spectral bands | 1456 | 1088 |
| Panchromatic | 2464 | 2056 |

The raw TIFF images use unsigned 16-bit
integer storage.

Each complete capture group contains six
associated image files.

## 5. Dataset Inventory

| Dataset | Capture Groups | Image Files |
|---|---:|---:|
| Reduced dataset | 24 | 144 |
| Full dataset | 735 | 4410 |

The completed UAV-GEOINT experiments use the
following subsets:

| Experiment | Capture Groups | Image Files |
|---|---:|---:|
| E01 | 24 | 144 |
| E02 | 100 | 600 |
| E03 | 250 | 1500 |

The complete dataset reconstruction was deferred.

No E04 reconstruction results are included
in this release.

## 6. Experimental Sampling

The reduced dataset defines the initial E01
study area.

E02 and E03 expand the sampled spatial coverage
using capture-position metadata.

The experiments originate from the same
acquisition campaign.

They are not independent temporal observations
and must not be interpreted as vegetation
growth measurements.

## 7. Photogrammetric Products

OpenDroneMap generated three principal
geospatial products:

- Multispectral orthomosaic.
- Digital Surface Model (DSM).
- Digital Terrain Model (DTM).

Recorded OpenDroneMap source revision:

95bc0d8aab78f8ac1bfb324000958f294479a8e6

Source repository:

https://github.com/OpenDroneMap/ODM

The requested reconstruction pixel resolution
was five centimeters.

The actual raster pixel dimensions were
determined from the affine transformations.

## 8. Coordinate Reference System

The reconstructed geospatial products use:

EPSG:32632

WGS 84 / UTM zone 32N.

The projected coordinate system uses meters,
supporting planar area and distance calculations.

The spatial reference does not independently
establish absolute positional accuracy.

## 9. Reconstructed Orthomosaic Band Order

The reconstructed multispectral orthomosaics
use a different band order from the raw
capture filename convention.

| Raster Band | Description |
|---|---|
| 1 | Red |
| 2 | Green |
| 3 | Blue |
| 4 | Near Infrared |
| 5 | Red Edge |
| 6 | Panchromatic |
| 7 | Alpha mask |

The distinction between raw image numbering
and reconstructed raster band numbering is
important for correct spectral calculations.

The reconstructed orthomosaic uses floating-point
storage.

The alpha band identifies valid image coverage.

## 10. Radiometric Data Considerations

Camera-based radiometric calibration was used.

Independent reflectance validation was not
performed.

Negative calibrated values were excluded from
the relevant spectral calculations.

Values greater than one were not automatically
clipped in the primary analysis.

The calibrated products should not be treated
as independently validated absolute reflectance.

## 11. Deployment Dataset

The application consumes previously generated
geospatial products.

The deployment contains thirty-four Cloud
Optimized GeoTIFF assets.

| Experiment | COG Assets |
|---|---:|
| E01 | 28 |
| E02 | 3 |
| E03 | 3 |
| Total | 34 |

### E01 Product Categories

| Category | Asset Count |
|---|---:|
| Orthomosaic and elevation models | 3 |
| Spectral indices | 6 |
| Structural products | 8 |
| Classification maps | 4 |
| Vegetation model-vote maps | 4 |
| Feature cube | 1 |
| Common support mask | 1 |
| Selected model ambiguity map | 1 |
| Total | 28 |

E02 and E03 each contain an orthomosaic,
a DSM and a DTM.

The full original UAV image collection is
not required by the deployed application.

## 12. Deployment Data Organization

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

Additional inventory and conversion metadata
files are included in the deployment dataset.

The directory contains the geospatial
products needed by the application.

It is excluded from Git and Docker build
contexts to avoid unnecessary duplication
and large repository sizes.

## 13. Cloud Optimized GeoTIFF Configuration

The scientific raster products were converted
using:

- Internal 256 by 256 pixel tiles.
- DEFLATE compression.
- Nearest-neighbor overview generation.
- Preserved base-resolution raster values.
- Preserved raster masks and georeferencing.

COG conversion was validated before deployment.

The total raster asset inventory occupies
approximately 183.65 MiB.

COG is an access-optimized representation.

Remote object-storage and HTTP range-request
performance remain unverified.

## 14. STAC Catalog

The deployment uses a static SpatioTemporal
Asset Catalog.

The catalog organizes three STAC Items,
corresponding to E01, E02 and E03.

Each Item references its associated raster
assets.

Relative asset references support relocation
of the complete dataset.

The deployment catalog was corrected to
remove machine-dependent Google Drive
shortcut paths.

All thirty-four references were verified
after relocation.

This is a static catalog rather than a
deployed STAC API service.

## 15. Data Quality and Reference Labels

The classification workflow uses visually
interpreted vegetation and exposed soil
reference polygons.

These annotations were generated for the
research experiment.

They are not independently surveyed
field-reference observations.

Classification outputs represent model
predictions.

Vegetation model-vote values should not
be interpreted as independently calibrated
probabilities.

## 16. Data Access and Installation

The source repository is intended to contain
software and documentation rather than the
complete raster dataset.

The application requires a compatible
deployment dataset under the data directory.

The validated dataset can be distributed
separately as a versioned archive, following
release and redistribution review.

A public download location has not yet
been established.

The original raw dataset can be obtained
from the upstream repositories.

Downloading the raw imagery alone does
not provide the processed deployment
dataset.

## 17. Data Integrity

SHA-256 checksums are used to record
release file integrity.

The integrity manifest must be regenerated
after changes to the release files.

Checksums verify file content consistency.

They do not establish scientific accuracy,
data authenticity beyond a trusted reference,
or independent ground validation.

## 18. Attribution

UAV-GEOINT acknowledges:

- The original Buergewald dataset providers.
- The idt-fhac dataset repository.
- OpenDroneMap and its contributors.
- The developers of the open-source
  scientific and geospatial libraries.

Original dataset:

https://github.com/idt-fhac/odm_data_buergewald

Reduced dataset:

https://github.com/OpenDroneMap/odm_data_buergewald

Dataset license:

CC0 1.0 Universal.

