# EMSR907 Wildfires in Crete Island, Greece: facilities

The facilities layers (`facilitiesA`) of the Copernicus EMS Rapid Mapping activation [EMSR907](https://mapping.emergency.copernicus.eu/activations/EMSR907/), Wildfires in Crete Island, Greece (Wildfire, Greece; event 2026-07-29, activated 2026-07-30): 4 features from 1 product package(s), AOI 01 Agia Galini. Rows by `damage_gra`: Possibly damaged (4). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR907. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR907] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr907-facilities.parquet` (GeoParquet), `emsr907-facilities.pmtiles` (tiles, layer `emsr907-facilities`), `styles/default.json`.

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesA` (4) |
| `product_type` | `GRA` (4) |
| `notation` | `Not Applicable` (4) |
| `det_method` | `Photo-interpretation` (4) |
| `damage_gra` | `Possibly damaged` (4) |
| `obj_type` | `23-Complex Constructions on Industrial Sites` (4) |
| `info` | `2302-Power plant constructions` (4) |
| `dmg_src_name` | `WorldView-3` (4) |
| `or_src_name` | `Open Street Map` (4) |

## Provenance

From the EMS Rapid Mapping API record of EMSR907 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr907/emsr907-facilities/collection.json).
