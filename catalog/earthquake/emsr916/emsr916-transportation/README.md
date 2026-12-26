# EMSR916 Earthquake in Colombia: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR916](https://mapping.emergency.copernicus.eu/activations/EMSR916/), Earthquake in Colombia (Earthquake, Colombia): 13,299 features from 7 product package(s), AOI 01 Northern Cali, 02 Pereira, 03 Cali Center, 04 Quibdo Centre, 05 Istmina, 06 Buenaventura. Rows by `damage_gra`: No visible damage (11,589), Not Analysed (1,684), Damaged (26). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR916. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR916] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr916-transportation.parquet` (GeoParquet), `emsr916-transportation.pmtiles` (tiles, layer `emsr916-transportation`), `styles/default.json`.

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (13,299) |
| `product_type` | `GRA` (13,299) |
| `notation` | `Not Applicable` (13,299) |
| `det_method` | `Photo-interpretation` (11,628), `Not Applicable` (1,671) |
| `damage_gra` | `No visible damage` (11,589), `Not Analysed` (1,684), `Damaged` (26) |
| `obj_type` | `211-Highways, Streets and Roads` (13,191), `212-Railways` (86), `213-Airfield` (20), `215-Harbours, waterways, dams and other waterworks ` (ends with U+00A0) (2) |
| `info` | `21122-Local Road` (11,170), `21121-Secondary Road` (987), `21120-Primary Road` (750), `2111-Highways` (148) |
| `dmg_src_name` | `Pleiades-1A-1B` (7,234), `Pleiades Neo` (5,763), `SkySat` (302) |
| `or_src_name` | `Open Street Map` (13,016), `Pleiades-1A-1B` (283) |

## Provenance

From the EMS Rapid Mapping API record of EMSR916 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR916_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2
- `EMSR916_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR916_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR916_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR916_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR916_AOI06_GRA_MONIT01_v2.zip`: AOI 06, Grading, monitoring 1, version 2
- `EMSR916_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr916/emsr916-transportation/collection.json).
