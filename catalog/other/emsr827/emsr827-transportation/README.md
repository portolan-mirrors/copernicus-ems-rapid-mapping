# EMSR827 Public Event in Bavaria, Germany: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR827](https://mapping.emergency.copernicus.eu/activations/EMSR827/), Public Event in Bavaria, Germany (Other, Germany): 4,369 features from 6 product package(s), AOI 01 Sinbronn. Rows by `damage_gra`: No visible damage (4,369). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR827. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR827] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr827-transportation.parquet` (GeoParquet), `emsr827-transportation.pmtiles` (tiles, layer `emsr827-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (4,369) |
| `product_type` | `GRA` (4,369) |
| `notation` | `Not Applicable` (4,369) |
| `det_method` | `Photo-interpretation` (4,369) |
| `damage_gra` | `No visible damage` (4,369) |
| `obj_type` | `211-Highways, Streets and Roads` (4,357), `213-Airfield` (12) |
| `info` | `21124-Cart Track` (3,144), `21122-Local Road` (899), `21121-Secondary Road` (248), `21120-Primary Road` (66) |
| `dmg_src_name` | `Pleiades Neo` (1,864), `WorldView-3` (852), `WorldView-2` (852), `Legion` (801) |
| `or_src_name` | `Open Street Map` (1,839), `WorldView-3` (717), `WorldView-2` (717), `Legion` (567) |

## Provenance

From the EMS Rapid Mapping API record of EMSR827 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR827_AOI01_GRA_MONIT01_v1.zip`: AOI 01, Grading, monitoring 1, version 1
- `EMSR827_AOI01_GRA_MONIT02_v1.zip`: AOI 01, Grading, monitoring 2, version 1
- `EMSR827_AOI01_GRA_MONIT03_v1.zip`: AOI 01, Grading, monitoring 3, version 1
- `EMSR827_AOI01_GRA_MONIT04_v1.zip`: AOI 01, Grading, monitoring 4, version 1
- `EMSR827_AOI01_GRA_MONIT05_v1.zip`: AOI 01, Grading, monitoring 5, version 1
- `EMSR827_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/other/emsr827/emsr827-transportation/collection.json).
