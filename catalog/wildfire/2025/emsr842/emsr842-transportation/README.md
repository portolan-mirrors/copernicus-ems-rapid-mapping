# EMSR842 Wildfire in Spain and Portugal: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR842](https://mapping.emergency.copernicus.eu/activations/EMSR842/), Wildfire in Spain and Portugal (Wildfire, Spain): 354 features from 2 product package(s), AOI 01 Zamora, 02 Pendilla de Arbas. Rows by `damage_gra`: No visible damage (333), Not Analysed (11), Damaged (5), and 1 more values (5 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR842. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR842] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr842-transportation.parquet` (GeoParquet), `emsr842-transportation.pmtiles` (tiles, layer `emsr842-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (354) |
| `product_type` | `GRA` (354) |
| `notation` | `Not Applicable` (354) |
| `det_method` | `Not Applicable` (196), `Photo-interpretation` (158) |
| `damage_gra` | `No visible damage` (333), `Not Analysed` (11), `Damaged` (5), `Possibly damaged` (5) |
| `obj_type` | `211-Highways, Streets and Roads` (343), `212-Railways` (11) |
| `info` | `21124-Cart Track` (197), `21122-Local Road` (110), `2111-Highways` (36), `2121-Long-distance railways` (11) |
| `dmg_src_name` | `Pleiades-1A-1B` (196), `GeoSat-2` (158) |
| `or_src_name` | `Open Street Map` (354) |

## Provenance

From the EMS Rapid Mapping API record of EMSR842 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR842_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR842_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr842/emsr842-transportation/collection.json).
