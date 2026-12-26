# EMSR884 Earthquake in Venezuela: transportation

The transportation layers (`transportationL`, `transportationA`) of the Copernicus EMS Rapid Mapping activation [EMSR884](https://mapping.emergency.copernicus.eu/activations/EMSR884/), Earthquake in Venezuela (Earthquake, Venezuela; event 2026-06-24, activated 2026-06-25): 46,292 features from 10 product package(s), AOI 02 Caracas, 05 Santa Cruz, 06 Moron, 08 San Felipe, 12 Caraballeda. Rows by `damage_gra`: No visible damage (36,530), Not Analysed (9,758), Damaged (3), and 1 more value (1 row). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR884. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR884] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr884-transportation.parquet` (GeoParquet), `emsr884-transportation.pmtiles` (tiles, layer `emsr884-transportation`), `styles/default.json`.

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (46,289), `transportationA` (3) |
| `product_type` | `GRA` (46,292) |
| `notation` | `Not Applicable` (46,292) |
| `det_method` | `Photo-interpretation` (43,163), `Not Applicable` (3,129) |
| `damage_gra` | `No visible damage` (36,530), `Not Analysed` (9,758), `Damaged` (3), `Destroyed` (1) |
| `obj_type` | `211-Highways, Streets and Roads` (46,086), `212-Railways` (190), `213-Airfield` (16) |
| `info` | `21122-Local Road` (35,627), `21120-Primary Road` (5,604), `21121-Secondary Road` (2,022), `2111-Highways` (1,761) |
| `dmg_src_name` | `Pleiades Neo` (22,305), `Legion` (11,473), `WorldView-3` (5,104), `<null>` (4,351) |
| `or_src_name` | `Open Street Map` (41,247), `<null>` (5,045) |

## Provenance

From the EMS Rapid Mapping API record of EMSR884 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr884/emsr884-transportation/collection.json).
