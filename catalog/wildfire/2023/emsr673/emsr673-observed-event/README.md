# EMSR673 Wildfire in western Attica, Greece: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventP`, `observedEventA`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR673](https://mapping.emergency.copernicus.eu/activations/EMSR673/), Wildfire in western Attica, Greece (Wildfire, Greece): 85 features from 4 product package(s), AOI 01 Panakto. Rows by `notation`: Active Flames (64), Burnt area (15), Fire Fronts (6). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR673. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR673] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr673-observed-event.parquet` (GeoParquet), `emsr673-observed-event.pmtiles` (tiles, layer `emsr673-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventP` (64), `observedEventA` (15), `observedEventL` (6) |
| `product_type` | `DEL` (73), `GRA` (11), `FEP` (1) |
| `event_type` | `8-Wildfire` (85) |
| `obj_desc` | `Forest Fire` (85) |
| `notation` | `Active Flames` (64), `Burnt area` (15), `Fire Fronts` (6) |
| `det_method` | `Photo-interpretation` (85) |
| `dmg_src_name` | `Pleiades-1A-1B` (73), `WorldView-2` (11), `Sentinel-3` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR673 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR673_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR673_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR673_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1
- `EMSR673_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr673/emsr673-observed-event/collection.json).
