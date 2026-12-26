# EMSR920 Wildfire in Huertgen Forest, Germany and Belgium: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR920](https://mapping.emergency.copernicus.eu/activations/EMSR920/), Wildfire in Huertgen Forest, Germany and Belgium (Wildfire, Germany, Belgium): 4,153 features from 2 product package(s), AOI 01 Huertgen Forest, 03 Hautes - Fagnes. Rows by `damage_gra`: No visible damage (4,153). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR920. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR920] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr920-transportation.parquet` (GeoParquet), `emsr920-transportation.pmtiles` (tiles, layer `emsr920-transportation`), `styles/default.json`.

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (4,153) |
| `product_type` | `GRA` (4,153) |
| `notation` | `Not Applicable` (4,153) |
| `det_method` | `Photo-interpretation` (4,153) |
| `damage_gra` | `No visible damage` (4,153) |
| `obj_type` | `211-Highways, Streets and Roads` (4,141), `212-Railways` (11), `213-Airfield` (1) |
| `info` | `21124-Cart Track` (2,149), `21122-Local Road` (1,442), `21120-Primary Road` (396), `21121-Secondary Road` (154) |
| `dmg_src_name` | `GeoSat-2` (2,965), `WorldView-3` (1,188) |
| `or_src_name` | `Open Street Map` (4,153) |

## Provenance

From the EMS Rapid Mapping API record of EMSR920 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR920_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR920_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr920/emsr920-transportation/collection.json).
