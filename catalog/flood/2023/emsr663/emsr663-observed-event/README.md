# EMSR663 Flood in Mozambique: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR663](https://mapping.emergency.copernicus.eu/activations/EMSR663/), Flood in Mozambique (Flood, Mozambique; event 2023-03-12, activated 2023-05-15): 355 features from 1 product package(s), AOI 01 Burnett. Rows by `notation`: Flooded area (261), Flood trace (94). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR663. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR663] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr663-observed-event.parquet` (GeoParquet), `emsr663-observed-event.pmtiles` (tiles, layer `emsr663-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (355) |
| `product_type` | `GRA` (355) |
| `event_type` | `5-Flood` (355) |
| `obj_desc` | `Riverine flood` (355) |
| `notation` | `Flooded area` (261), `Flood trace` (94) |
| `det_method` | `Photo-interpretation` (355) |
| `dmg_src_name` | `Pleiades-1A-1B` (355) |

## Provenance

From the EMS Rapid Mapping API record of EMSR663 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr663/emsr663-observed-event/collection.json).
