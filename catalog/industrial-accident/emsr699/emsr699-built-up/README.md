# EMSR699 Industrial accident in Osijek, Croatia: built-up areas and damage

The built-up areas and damage layers (`builtUpA`) of the Copernicus EMS Rapid Mapping activation [EMSR699](https://mapping.emergency.copernicus.eu/activations/EMSR699/), Industrial accident in Osijek, Croatia (Industrial accident, Croatia; event 2023-10-04, activated 2023-10-09): 4 features from 1 product package(s), AOI 01 Brijest. Rows by `damage_gra`: Possibly damaged (3), Damaged (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR699. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR699] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr699-built-up.parquet` (GeoParquet), `emsr699-built-up.pmtiles` (tiles, layer `emsr699-built-up`), `styles/default.json`.

## Columns

32 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `real`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpA` (4) |
| `product_type` | `GRA` (4) |
| `notation` | `Building footprint` (4) |
| `det_method` | `Photo-interpretation` (4) |
| `damage_gra` | `Possibly damaged` (3), `Damaged` (1) |
| `obj_type` | `12-Non-residential Buildings` (4) |
| `info` | `125-Industrial buildings and warehouses` (4) |
| `dmg_src_name` | `Pleiades Neo` (4) |
| `or_src_name` | `Open Street Map` (2), `ESRI World Imagery` (1), `Pleiades Neo` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR699 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/industrial-accident/emsr699/emsr699-built-up/collection.json).
