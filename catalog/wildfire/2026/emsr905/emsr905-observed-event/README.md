# EMSR905 Wildfires in Plana Baixa, Spain: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR905](https://mapping.emergency.copernicus.eu/activations/EMSR905/), Wildfires in Plana Baixa, Spain (Wildfire, Spain; event 2026-07-25, activated 2026-07-26): 4,897 features from 6 product package(s), AOI 01 Artana. Rows by `notation`: Burnt area (4,794), Active Flames (80), Fire Fronts (23). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR905. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR905] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr905-observed-event.parquet` (GeoParquet), `emsr905-observed-event.pmtiles` (tiles, layer `emsr905-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (4,794), `observedEventP` (80), `observedEventL` (23) |
| `product_type` | `DEL` (4,495), `GRA` (402) |
| `event_type` | `8-Wildfire` (4,897) |
| `obj_desc` | `Forest Fire` (4,897) |
| `notation` | `Burnt area` (4,794), `Active Flames` (80), `Fire Fronts` (23) |
| `det_method` | `Semi-automatic extraction` (4,794), `Photo-interpretation` (103) |
| `dmg_src_name` | `Legion` (1,696), `WorldView-2` (1,260), `SPOT-6-7` (1,007), `Sentinel-2` (934) |

## Provenance

From the EMS Rapid Mapping API record of EMSR905 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr905/emsr905-observed-event/collection.json).
