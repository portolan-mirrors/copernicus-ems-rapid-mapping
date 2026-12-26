# EMSR736 Wildfire in Gjirokastra and Vlora, Albania: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR736](https://mapping.emergency.copernicus.eu/activations/EMSR736/), Wildfire in Gjirokastra and Vlora, Albania (Wildfire, Albania): 260 features from 4 product package(s), AOI 01 Frashtan. Rows by `notation`: Burnt area (137), Active Flames (92), Fire Fronts (31). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR736. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR736] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr736-observed-event.parquet` (GeoParquet), `emsr736-observed-event.pmtiles` (tiles, layer `emsr736-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (137), `observedEventP` (92), `observedEventL` (31) |
| `product_type` | `DEL` (195), `GRA` (65) |
| `event_type` | `8-Wildfire` (260) |
| `obj_desc` | `Forest Fire` (260) |
| `notation` | `Burnt area` (137), `Active Flames` (92), `Fire Fronts` (31) |
| `det_method` | `Photo-interpretation` (131), `Semi-automatic extraction` (129) |
| `dmg_src_name` | `Sentinel-2` (91), `Pleiades-1A-1B` (71), `SPOT-6-7` (65), `WorldView-2` (33) |

## Provenance

From the EMS Rapid Mapping API record of EMSR736 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR736_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR736_AOI01_DEL_MONIT02_v3.zip`: AOI 01, Delineation, monitoring 2, version 3
- `EMSR736_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR736_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr736/emsr736-observed-event/collection.json).
