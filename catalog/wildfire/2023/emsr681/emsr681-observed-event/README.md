# EMSR681 Wildfire in Portugal: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR681](https://mapping.emergency.copernicus.eu/activations/EMSR681/), Wildfire in Portugal (Wildfire, Portugal; event 2023-08-04, activated 2023-08-05): 2 features from 1 product package(s), AOI 01 Carrascal. Rows by `notation`: Burnt area (2). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR681. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR681] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr681-observed-event.parquet` (GeoParquet), `emsr681-observed-event.pmtiles` (tiles, layer `emsr681-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (2) |
| `product_type` | `DEL` (2) |
| `event_type` | `8-Wildfire` (2) |
| `obj_desc` | `Forest Fire` (2) |
| `notation` | `Burnt area` (2) |
| `det_method` | `Photo-interpretation` (2) |
| `dmg_src_name` | `SPOT-6-7` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR681 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr681/emsr681-observed-event/collection.json).
