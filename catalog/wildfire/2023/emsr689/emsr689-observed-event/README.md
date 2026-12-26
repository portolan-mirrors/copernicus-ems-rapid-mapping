# EMSR689 Wildfire in Rodopi, Greece: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR689](https://mapping.emergency.copernicus.eu/activations/EMSR689/), Wildfire in Rodopi, Greece (Wildfire, Greece): 407 features from 7 product package(s), AOI 01 Sostis, 02 Gratini. Rows by `notation`: Burnt area (383), Active Flames (21), Fire Fronts (3). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR689. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR689] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr689-observed-event.parquet` (GeoParquet), `emsr689-observed-event.pmtiles` (tiles, layer `emsr689-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (383), `observedEventP` (21), `observedEventL` (3) |
| `product_type` | `DEL` (407) |
| `event_type` | `8-Wildfire` (407) |
| `obj_desc` | `Forest Fire` (407) |
| `notation` | `Burnt area` (383), `Active Flames` (21), `Fire Fronts` (3) |
| `det_method` | `Photo-interpretation` (407) |
| `dmg_src_name` | `GeoEye-1` (165), `WorldView-2` (96), `WorldView-3` (92), `Pleiades-1A-1B` (52) |

## Provenance

From the EMS Rapid Mapping API record of EMSR689 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR689_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR689_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR689_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR689_AOI01_DEL_MONIT04_v1.zip`: AOI 01, Delineation, monitoring 4, version 1
- `EMSR689_AOI01_DEL_MONIT05_v3.zip`: AOI 01, Delineation, monitoring 5, version 3
- `EMSR689_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR689_AOI02_DEL_PRODUCT_v2.zip`: AOI 02, Delineation, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr689/emsr689-observed-event/collection.json).
