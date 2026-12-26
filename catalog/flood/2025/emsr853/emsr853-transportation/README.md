# EMSR853 Flood in  Bolivia: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR853](https://mapping.emergency.copernicus.eu/activations/EMSR853/), Flood in  Bolivia (Flood, Bolivia): 13,108 features from 4 product package(s), AOI 04 El Torno, 06 Montero. Rows by `damage_gra`: No visible damage (10,327), Not Analysed (1,850), Possibly damaged (931). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR853. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR853] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr853-transportation.parquet` (GeoParquet), `emsr853-transportation.pmtiles` (tiles, layer `emsr853-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (13,108) |
| `product_type` | `GRA` (13,108) |
| `notation` | `Not Applicable` (13,108) |
| `det_method` | `Photo-interpretation` (9,812), `Not Applicable` (3,296) |
| `damage_gra` | `No visible damage` (10,327), `Not Analysed` (1,850), `Possibly damaged` (931) |
| `obj_type` | `211-Highways, Streets and Roads` (13,050), `212-Railways` (58) |
| `info` | `21122-Local Road` (10,294), `21124-Cart Track` (2,400), `2111-Highways` (218), `21121-Secondary Road` (72) |
| `dmg_src_name` | `Legion` (6,562), `WorldView-3` (5,077), `Pleiades-1A-1B` (1,469) |
| `or_src_name` | `Open Street Map` (13,108) |

## Provenance

From the EMS Rapid Mapping API record of EMSR853 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR853_AOI04_GRA_MONIT01_v1.zip`: AOI 04, Grading, monitoring 1, version 1
- `EMSR853_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR853_AOI06_GRA_MONIT01_v1.zip`: AOI 06, Grading, monitoring 1, version 1
- `EMSR853_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr853/emsr853-transportation/collection.json).
