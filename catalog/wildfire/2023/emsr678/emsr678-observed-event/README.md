# EMSR678 Wildfire in Euboea Prefecture, Greece: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR678](https://mapping.emergency.copernicus.eu/activations/EMSR678/), Wildfire in Euboea Prefecture, Greece (Wildfire, Greece): 18 features from 4 product package(s), AOI 01 Karistos. Rows by `notation`: Burnt area (15), Active Flames (2), Fire Fronts (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR678. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR678] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr678-observed-event.parquet` (GeoParquet), `emsr678-observed-event.pmtiles` (tiles, layer `emsr678-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (15), `observedEventP` (2), `observedEventL` (1) |
| `product_type` | `GRA` (8), `DEL` (7), `FEP` (3) |
| `event_type` | `8-Wildfire` (18) |
| `obj_desc` | `Forest Fire` (18) |
| `notation` | `Burnt area` (15), `Active Flames` (2), `Fire Fronts` (1) |
| `det_method` | `Photo-interpretation` (18) |
| `dmg_src_name` | `Pleiades-1A-1B` (15), `Sentinel-3` (3) |

## Provenance

From the EMS Rapid Mapping API record of EMSR678 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR678_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR678_AOI01_FEP_PRODUCT_v2.zip`: AOI 01, First Estimate, first product, version 2
- `EMSR678_AOI01_GRA_MONIT01_v1.zip`: AOI 01, Grading, monitoring 1, version 1
- `EMSR678_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr678/emsr678-observed-event/collection.json).
