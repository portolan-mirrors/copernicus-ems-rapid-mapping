# EMSR913 Wildfire in Huelva, Spain: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR913](https://mapping.emergency.copernicus.eu/activations/EMSR913/), Wildfire in Huelva, Spain (Wildfire, Spain): 11,519 features from 9 product package(s), AOI 01 Niebla. Rows by `notation`: Burnt area (10,530), Active Flames (682), Fire Fronts (307). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR913. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR913] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr913-observed-event.parquet` (GeoParquet), `emsr913-observed-event.pmtiles` (tiles, layer `emsr913-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (10,530), `observedEventP` (682), `observedEventL` (307) |
| `product_type` | `DEL` (9,502), `GRA` (1,992), `FEP` (25) |
| `event_type` | `8-Wildfire` (11,519) |
| `obj_desc` | `Forest Fire` (11,519) |
| `notation` | `Burnt area` (10,530), `Active Flames` (682), `Fire Fronts` (307) |
| `det_method` | `Semi-automatic extraction` (10,530), `Photo-interpretation` (989) |
| `dmg_src_name` | `Legion` (7,623), `WorldView-3` (1,992), `SPOT-6-7` (1,879), `PlanetScope` (25) |

## Provenance

From the EMS Rapid Mapping API record of EMSR913 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR913_AOI01_DEL_MONIT01_v2.zip`: AOI 01, Delineation, monitoring 1, version 2
- `EMSR913_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR913_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR913_AOI01_DEL_MONIT04_v2.zip`: AOI 01, Delineation, monitoring 4, version 2
- `EMSR913_AOI01_DEL_MONIT05_v1.zip`: AOI 01, Delineation, monitoring 5, version 1
- `EMSR913_AOI01_DEL_MONIT06_v1.zip`: AOI 01, Delineation, monitoring 6, version 1
- `EMSR913_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR913_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1
- `EMSR913_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr913/emsr913-observed-event/collection.json).
