# EMSR677 Wildfire in Corfu, Greece: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR677](https://mapping.emergency.copernicus.eu/activations/EMSR677/), Wildfire in Corfu, Greece (Wildfire, Greece): 101 features from 6 product package(s), AOI 01 Kerkira. Rows by `notation`: Burnt area (69), Active Flames (24), Fire Fronts (8). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR677. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR677] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr677-observed-event.parquet` (GeoParquet), `emsr677-observed-event.pmtiles` (tiles, layer `emsr677-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (69), `observedEventP` (24), `observedEventL` (8) |
| `product_type` | `DEL` (84), `GRA` (16), `FEP` (1) |
| `event_type` | `8-Wildfire` (101) |
| `obj_desc` | `Forest Fire` (101) |
| `notation` | `Burnt area` (69), `Active Flames` (24), `Fire Fronts` (8) |
| `det_method` | `Photo-interpretation` (101) |
| `dmg_src_name` | `Pleiades-1A-1B` (49), `Sentinel-2` (30), `GeoEye-1` (21), `Sentinel-3` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR677 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR677_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR677_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR677_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR677_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR677_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1
- `EMSR677_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr677/emsr677-observed-event/collection.json).
