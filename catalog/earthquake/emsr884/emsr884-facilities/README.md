# EMSR884 Earthquake in Venezuela: facilities

The facilities layers (`facilitiesA`) of the Copernicus EMS Rapid Mapping activation [EMSR884](https://mapping.emergency.copernicus.eu/activations/EMSR884/), Earthquake in Venezuela (Earthquake, Venezuela): 12 features from 2 product package(s), AOI 12 Caraballeda. Rows by `damage_gra`: Damaged (8), Possibly damaged (4). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR884. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR884] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr884-facilities.parquet` (GeoParquet), `emsr884-facilities.pmtiles` (tiles, layer `emsr884-facilities`), `styles/default.json`.

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesA` (12) |
| `product_type` | `GRA` (12) |
| `notation` | `Not Applicable` (12) |
| `det_method` | `Photo-interpretation` (12) |
| `damage_gra` | `Damaged` (8), `Possibly damaged` (4) |
| `obj_type` | `24-Other Civil Engineering Works` (10), `23-Complex Constructions on Industrial Sites` (2) |
| `info` | `2411-Sports grounds` (8), `2302-Power plant constructions` (2), `2412-Other sport and recreation constructions` (2) |
| `dmg_src_name` | `Legion` (12) |
| `or_src_name` | `Open Street Map` (12) |

## Provenance

From the EMS Rapid Mapping API record of EMSR884 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR884_AOI12_GRA_MONIT01_v3.zip`: AOI 12, Grading, monitoring 1, version 3
- `EMSR884_AOI12_GRA_MONIT02_v1.zip`: AOI 12, Grading, monitoring 2, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr884/emsr884-facilities/collection.json).
