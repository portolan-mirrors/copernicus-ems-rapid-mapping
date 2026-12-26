# EMSR734 Tropical Cyclone BERYL-24, Caribbean and Central America.: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR734](https://mapping.emergency.copernicus.eu/activations/EMSR734/), Tropical Cyclone BERYL-24, Caribbean and Central America. (Storm, Mexico, Saint Vincent and the Grenadines, Grenada, Barbados, Jamaica): 41 features from 2 product package(s), AOI 09 Bequia, 17 Campeche. Rows by `notation`: Flooded area (35), Flood trace (6). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR734. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR734] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr734-observed-event.parquet` (GeoParquet), `emsr734-observed-event.pmtiles` (tiles, layer `emsr734-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (41) |
| `product_type` | `GRA` (41) |
| `event_type` | `5-Flood` (41) |
| `obj_desc` | `Flash flood` (41) |
| `notation` | `Flooded area` (35), `Flood trace` (6) |
| `det_method` | `Photo-interpretation` (41) |
| `dmg_src_name` | `GeoEye-1` (34), `Pleiades-1A-1B` (7) |

## Provenance

From the EMS Rapid Mapping API record of EMSR734 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR734_AOI09_GRA_PRODUCT_v2.zip`: AOI 09, Grading, first product, version 2
- `EMSR734_AOI17_GRA_PRODUCT_v1.zip`: AOI 17, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr734/emsr734-observed-event/collection.json).
