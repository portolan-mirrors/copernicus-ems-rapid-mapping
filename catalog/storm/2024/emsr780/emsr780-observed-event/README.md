# EMSR780 Tropical Cyclone CHIDO in Mayotte, France: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR780](https://mapping.emergency.copernicus.eu/activations/EMSR780/), Tropical Cyclone CHIDO in Mayotte, France (Storm, France; event 2024-12-14, activated 2024-12-13): 247 features from 1 product package(s), AOI 08 Dembeni. Rows by `notation`: Flood trace (247). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR780. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR780] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr780-observed-event.parquet` (GeoParquet), `emsr780-observed-event.pmtiles` (tiles, layer `emsr780-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (247) |
| `product_type` | `GRA` (247) |
| `event_type` | `5-Flood` (247) |
| `obj_desc` | `Flash flood` (247) |
| `notation` | `Flood trace` (247) |
| `det_method` | `Photo-interpretation` (247) |
| `dmg_src_name` | `Pleiades-1A-1B` (135), `Pleiades Neo` (112) |

## Provenance

From the EMS Rapid Mapping API record of EMSR780 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr780/emsr780-observed-event/collection.json).
