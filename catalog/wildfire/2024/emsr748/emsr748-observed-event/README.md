# EMSR748 Wildfire in Central Madeira, Portugal: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR748](https://mapping.emergency.copernicus.eu/activations/EMSR748/), Wildfire in Central Madeira, Portugal (Wildfire, Portugal): 169 features from 6 product package(s), AOI 01 Central Madeira. Rows by `notation`: Burnt area (87), Active Flames (71), Fire Fronts (11). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR748. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR748] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr748-observed-event.parquet` (GeoParquet), `emsr748-observed-event.pmtiles` (tiles, layer `emsr748-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (87), `observedEventP` (71), `observedEventL` (11) |
| `product_type` | `DEL` (169) |
| `event_type` | `8-Wildfire` (169) |
| `obj_desc` | `Forest Fire` (169) |
| `notation` | `Burnt area` (87), `Active Flames` (71), `Fire Fronts` (11) |
| `det_method` | `Semi-automatic extraction` (101), `Photo-interpretation` (68) |
| `dmg_src_name` | `WorldView-3` (80), `Pleiades-1A-1B` (62), `GeoEye-1` (27) |

## Provenance

From the EMS Rapid Mapping API record of EMSR748 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR748_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR748_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR748_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR748_AOI01_DEL_MONIT04_v1.zip`: AOI 01, Delineation, monitoring 4, version 1
- `EMSR748_AOI01_DEL_MONIT05_v1.zip`: AOI 01, Delineation, monitoring 5, version 1
- `EMSR748_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr748/emsr748-observed-event/collection.json).
