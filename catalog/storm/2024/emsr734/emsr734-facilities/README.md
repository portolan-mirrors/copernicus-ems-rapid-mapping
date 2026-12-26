# EMSR734 Tropical Cyclone BERYL-24, Caribbean and Central America.: facilities

The facilities layers (`facilitiesA`) of the Copernicus EMS Rapid Mapping activation [EMSR734](https://mapping.emergency.copernicus.eu/activations/EMSR734/), Tropical Cyclone BERYL-24, Caribbean and Central America. (Storm, Mexico, Saint Vincent and the Grenadines, Grenada, Barbados, Jamaica): 5 features from 3 product package(s), AOI 04 Union Island, 09 Bequia, 12 Salt Savannah. Rows by `damage_gra`: Damaged (3), Destroyed (1), Possibly damaged (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR734. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR734] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr734-facilities.parquet` (GeoParquet), `emsr734-facilities.pmtiles` (tiles, layer `emsr734-facilities`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesA` (5) |
| `product_type` | `GRA` (5) |
| `notation` | `Not Applicable` (5) |
| `det_method` | `Photo-interpretation` (5) |
| `damage_gra` | `Damaged` (3), `Destroyed` (1), `Possibly damaged` (1) |
| `obj_type` | `24-Other Civil Engineering Works` (3), `215-Harbours, waterways, dams and other waterworks` (1), `23-Complex Constructions on Industrial Sites` (1) |
| `info` | `2412-Other sport and recreation constructions` (3), `21513-Breakwater` (1), `2302-Power plant constructions` (1) |
| `dmg_src_name` | `WorldView-2` (3), `Pleiades-1A-1B` (2) |
| `or_src_name` | `Open Street Map` (5) |

## Provenance

From the EMS Rapid Mapping API record of EMSR734 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR734_AOI04_GRA_PRODUCT_v3.zip`: AOI 04, Grading, first product, version 3
- `EMSR734_AOI09_GRA_PRODUCT_v2.zip`: AOI 09, Grading, first product, version 2
- `EMSR734_AOI12_GRA_PRODUCT_v2.zip`: AOI 12, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr734/emsr734-facilities/collection.json).
