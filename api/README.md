# UAV-GEOINT API v0.1.0
Read-only prototype on local COG assets. No authentication, no public binding or deployment. Install the saved UAV-GEOINT SDK first and then requirements.txt. Set UAV_GEOINT_CATALOG to the absolute local path to catalog.json. Run `python -m uvicorn backend:app_factory --factory --host 127.0.0.1 --port 8000` from this directory. Visit http://127.0.0.1:8000/docs on the same machine. `python -m pytest -q tests` runs synthetic API tests. This API exposes catalog identifiers rather than arbitrary filesystem paths. The catalog and asset directory are trusted local inputs; do not accept untrusted uploads or public traffic without further security review.

## Endpoints
- GET /health, /experiments, /assets/{experiment}
- GET /raster/info?experiment=E01&key=ndvi
- GET /raster/statistics?experiment=E01&key=ndvi&band=1 (population standard deviation, finite unmasked pixels only)
- GET /raster/preview?experiment=E03&key=orthomosaic&max_size=512
- GET /tiles/{z}/{x}/{y}.png?experiment=E01&key=ndvi (XYZ, EPSG:3857)

RGB uses fixed 0–0.5 reflectance display range, spectral indices -1–1, votes/ambiguity 0–1; these are visualization choices, not scientific clipping of saved assets. Class 1 vegetation is green and class 2 exposed soil brown; predictions are not field-validated labels. Other single-band previews use local 2nd–98th percentile stretch. Unsupported tile styles and multi-band feature cube previews return 422. Native tiles use nearest neighbor, explicit alpha and NoData, and read a clipped source window with a 10 million pixel budget; low zoom may still read the entire small raster. No remote range-request performance claim. No CORS configuration yet; add only specific frontend origins during notebook 13 or serve frontend from same origin.
