# EMSR936 Flood in Ecuador: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `floodDepthA`, `modelledEventA`, `maximumFloodExtentA`) of the Copernicus EMS Rapid Mapping activation [EMSR936](https://mapping.emergency.copernicus.eu/activations/EMSR936/), Flood in Ecuador (Flood, Ecuador): 1,164 features from 3 product package(s), AOI 01 Milagro. Rows by `notation`: null on 335; Flooded area (697), Maximum flood extent (132). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR936. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR936] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr936-observed-event.parquet` (GeoParquet), `emsr936-observed-event.pmtiles` (tiles, layer `emsr936-observed-event`), `styles/default.json`.

## Columns

24 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (467), `floodDepthA` (335), `modelledEventA` (230), `maximumFloodExtentA` (132) |
| `product_type` | `DEL` (979), `FEP` (185) |
| `event_type` | `5-Flood` (829), `<null>` (335) |
| `obj_desc` | `Riverine flood` (829), `Estimated Flood Depth` (335) |
| `notation` | `Flooded area` (697), `<null>` (335), `Maximum flood extent` (132) |
| `det_method` | `Modelling` (697), `Semi-automatic extraction` (467) |
| `dmg_src_name` | `Not Applicable` (697), `Sentinel-1` (286), `TerraSAR-X` (181) |
| `value` | `<null>` (829), `Below 0.50` (243), `0.50 to 1.00` (80), `1.00 to 2.00` (12) |

## Provenance

From the EMS Rapid Mapping API record of EMSR936 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR936_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR936_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR936_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr936/emsr936-observed-event/collection.json).
