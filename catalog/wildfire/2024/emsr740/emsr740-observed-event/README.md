# EMSR740 Wildfire in the Slavyanka Mountain, Bulgaria and Greece: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR740](https://mapping.emergency.copernicus.eu/activations/EMSR740/), Wildfire in the Slavyanka Mountain, Bulgaria and Greece (Wildfire, Bulgaria; event 2024-07-24, activated 2024-07-24): 399 features from 21 product package(s), AOI 01 Slavyanka Mountain, 02 Karpelevo. Rows by `notation`: Burnt area (216), Active Flames (169), Fire Fronts (14). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR740. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR740] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr740-observed-event.parquet` (GeoParquet), `emsr740-observed-event.pmtiles` (tiles, layer `emsr740-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (216), `observedEventP` (169), `observedEventL` (14) |
| `product_type` | `DEL` (383), `GRA` (16) |
| `event_type` | `8-Wildfire` (399) |
| `obj_desc` | `Forest Fire` (399) |
| `notation` | `Burnt area` (216), `Active Flames` (169), `Fire Fronts` (14) |
| `det_method` | `Photo-interpretation` (338), `Semi-automatic extraction` (61) |
| `dmg_src_name` | `Pleiades-1A-1B` (118), `WorldView-2` (112), `GeoEye-1` (74), `Sentinel-2` (48) |

## Provenance

From the EMS Rapid Mapping API record of EMSR740 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr740/emsr740-observed-event/collection.json).
