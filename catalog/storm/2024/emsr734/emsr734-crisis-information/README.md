# EMSR734 Tropical Cyclone BERYL-24, Caribbean and Central America.: ancillary crisis information

The ancillary crisis information layers (`ancillaryCrisisInfoP`) of the Copernicus EMS Rapid Mapping activation [EMSR734](https://mapping.emergency.copernicus.eu/activations/EMSR734/), Tropical Cyclone BERYL-24, Caribbean and Central America. (Storm, Mexico, Saint Vincent and the Grenadines, Grenada, Barbados, Jamaica; event 2024-07-01, activated 2024-07-01): 5 features from 1 product package(s), AOI 07 Canouan. Rows by `obj_desc`: Blocked road / interruption (5). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR734. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR734] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr734-crisis-information.parquet` (GeoParquet), `emsr734-crisis-information.pmtiles` (tiles, layer `emsr734-crisis-information`), `styles/default.json`.

## Columns

29 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `obj_desc`, `elem_count`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `ancillaryCrisisInfoP` (5) |
| `product_type` | `GRA` (5) |
| `obj_desc` | `Blocked road / interruption` (5) |
| `notation` | `Not Applicable` (5) |
| `det_method` | `Photo-interpretation` (5) |
| `obj_type` | `Physical Barrier` (5) |
| `dmg_src_name` | `Pleiades-1A-1B` (5) |
| `or_src_name` | `Pleiades-1A-1B` (5) |

## Provenance

From the EMS Rapid Mapping API record of EMSR734 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr734/emsr734-crisis-information/collection.json).
