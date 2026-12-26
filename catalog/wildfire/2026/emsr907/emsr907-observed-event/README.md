# EMSR907 Wildfires in Crete Island, Greece: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR907](https://mapping.emergency.copernicus.eu/activations/EMSR907/), Wildfires in Crete Island, Greece (Wildfire, Greece): 383 features from 2 product package(s), AOI 01 Agia Galini. Rows by `notation`: Burnt area (343), Active Flames (26), Fire Fronts (14). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR907. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR907] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr907-observed-event.parquet` (GeoParquet), `emsr907-observed-event.pmtiles` (tiles, layer `emsr907-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (343), `observedEventP` (26), `observedEventL` (14) |
| `product_type` | `GRA` (250), `DEL` (133) |
| `event_type` | `8-Wildfire` (383) |
| `obj_desc` | `Forest Fire` (383) |
| `notation` | `Burnt area` (343), `Active Flames` (26), `Fire Fronts` (14) |
| `det_method` | `Semi-automatic extraction` (343), `Photo-interpretation` (40) |
| `dmg_src_name` | `WorldView-3` (250), `Sentinel-2` (133) |

## Provenance

From the EMS Rapid Mapping API record of EMSR907 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR907_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR907_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr907/emsr907-observed-event/collection.json).
