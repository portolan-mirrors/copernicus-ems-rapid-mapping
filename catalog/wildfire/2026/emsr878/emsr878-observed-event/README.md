# EMSR878 Wildfire in Mazovia, Poland: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR878](https://mapping.emergency.copernicus.eu/activations/EMSR878/), Wildfire in Mazovia, Poland (Wildfire, Poland; event 2026-05-27, activated 2026-05-28): 8 features from 1 product package(s), AOI 01 Miedzyles. Rows by `notation`: Burnt area (8). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR878. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR878] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr878-observed-event.parquet` (GeoParquet), `emsr878-observed-event.pmtiles` (tiles, layer `emsr878-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (8) |
| `product_type` | `DEL` (8) |
| `event_type` | `8-Wildfire` (8) |
| `obj_desc` | `Forest Fire` (8) |
| `notation` | `Burnt area` (8) |
| `det_method` | `Photo-interpretation` (8) |
| `dmg_src_name` | `GeoSat-2` (8) |

## Provenance

From the EMS Rapid Mapping API record of EMSR878 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr878/emsr878-observed-event/collection.json).
