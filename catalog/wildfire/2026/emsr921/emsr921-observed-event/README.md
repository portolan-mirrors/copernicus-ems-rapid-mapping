# EMSR921 Wildfire in Aragon, Spain: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR921](https://mapping.emergency.copernicus.eu/activations/EMSR921/), Wildfire in Aragon, Spain (Wildfire, Spain): 4,583 features from 4 product package(s), AOI 01 Santa Cruz del la Seros. Rows by `notation`: Burnt area (4,565), Fire Fronts (18). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR921. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR921] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr921-observed-event.parquet` (GeoParquet), `emsr921-observed-event.pmtiles` (tiles, layer `emsr921-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (4,565), `observedEventL` (18) |
| `product_type` | `GRA` (2,293), `DEL` (2,071), `FEP` (219) |
| `event_type` | `8-Wildfire` (4,583) |
| `obj_desc` | `Forest Fire` (4,583) |
| `notation` | `Burnt area` (4,565), `Fire Fronts` (18) |
| `det_method` | `Semi-automatic extraction` (4,565), `Photo-interpretation` (18) |
| `dmg_src_name` | `SPOT-6-7` (3,564), `Sentinel-2` (1,019) |

## Provenance

From the EMS Rapid Mapping API record of EMSR921 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR921_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR921_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR921_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1
- `EMSR921_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr921/emsr921-observed-event/collection.json).
