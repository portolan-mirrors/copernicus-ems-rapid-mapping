# EMSR781 Tropical Cyclone CHIDO in Mozambique: built-up areas and damage

The built-up areas and damage layers (`builtUpP`) of the Copernicus EMS Rapid Mapping activation [EMSR781](https://mapping.emergency.copernicus.eu/activations/EMSR781/), Tropical Cyclone CHIDO in Mozambique (Storm, Mozambique): 31,054 features from 7 product package(s), AOI 03 Metuge, 04 Mieze, 05 Mecufi, 06 Chiure, 07 Namapa, 08 Lurio, 09 Odinepa. Rows by `damage_gra`: Destroyed (20,940), Possibly damaged (6,278), Damaged (3,836). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR781. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR781] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr781-built-up.parquet` (GeoParquet), `emsr781-built-up.pmtiles` (tiles, layer `emsr781-built-up`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpP` (31,054) |
| `product_type` | `GRA` (31,054) |
| `notation` | `Building point` (31,054) |
| `det_method` | `Photo-interpretation` (31,054) |
| `damage_gra` | `Destroyed` (20,940), `Possibly damaged` (6,278), `Damaged` (3,836) |
| `obj_type` | `11-Residential Buildings` (26,641), `995-Unclassified` (4,128), `12-Non-residential Buildings` (285) |
| `info` | `997-Not Applicable` (30,769), `127-Other non-residential buildings` (178), `1263-School, university and research buildings` (63), `1280-Cemetery` (17) |
| `dmg_src_name` | `GeoEye-1` (12,698), `Pleiades Neo` (8,766), `WorldView-2` (7,983), `Pleiades-1A-1B` (1,188) |
| `or_src_name` | `WorldView-3` (9,209), `GeoEye-1` (8,864), `ESRI World Imagery` (8,808), `Open Street Map` (3,766) |

## Provenance

From the EMS Rapid Mapping API record of EMSR781 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR781_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR781_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR781_AOI05_GRA_PRODUCT_v2.zip`: AOI 05, Grading, first product, version 2
- `EMSR781_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1
- `EMSR781_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1
- `EMSR781_AOI08_GRA_PRODUCT_v1.zip`: AOI 08, Grading, first product, version 1
- `EMSR781_AOI09_GRA_PRODUCT_v1.zip`: AOI 09, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr781/emsr781-built-up/collection.json).
