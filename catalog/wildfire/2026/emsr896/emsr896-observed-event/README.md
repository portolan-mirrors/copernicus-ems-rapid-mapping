# EMSR896 Wildfire in Aragon, Spain: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR896](https://mapping.emergency.copernicus.eu/activations/EMSR896/), Wildfire in Aragon, Spain (Wildfire, Spain): 3,065 features from 5 product package(s), AOI 01 Asin. Rows by `notation`: Burnt area (2,964), Active Flames (83), Fire Fronts (18). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR896. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR896] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr896-observed-event.parquet` (GeoParquet), `emsr896-observed-event.pmtiles` (tiles, layer `emsr896-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (2,964), `observedEventP` (83), `observedEventL` (18) |
| `product_type` | `DEL` (2,451), `GRA` (473), `FEP` (141) |
| `event_type` | `8-Wildfire` (3,065) |
| `obj_desc` | `Forest Fire` (3,065) |
| `notation` | `Burnt area` (2,964), `Active Flames` (83), `Fire Fronts` (18) |
| `det_method` | `Photo-interpretation` (2,478), `Semi-automatic extraction` (587) |
| `dmg_src_name` | `Legion` (1,382), `Sentinel-2` (1,210), `SPOT-6-7` (473) |

## Provenance

From the EMS Rapid Mapping API record of EMSR896 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR896_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR896_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR896_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR896_AOI01_FEP_PRODUCT_v2.zip`: AOI 01, First Estimate, first product, version 2
- `EMSR896_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr896/emsr896-observed-event/collection.json).
