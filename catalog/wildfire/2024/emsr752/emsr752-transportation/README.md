# EMSR752 Wildfires in Saxony-Anhalt, Germany: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR752](https://mapping.emergency.copernicus.eu/activations/EMSR752/), Wildfires in Saxony-Anhalt, Germany (Wildfire, Germany): 24 features from 2 product package(s), AOI 01 Wernigerode, 02 Oranienbaum. Rows by `damage_gra`: Possibly damaged (24). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR752. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR752] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr752-transportation.parquet` (GeoParquet), `emsr752-transportation.pmtiles` (tiles, layer `emsr752-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (24) |
| `product_type` | `GRA` (24) |
| `notation` | `Not Applicable` (24) |
| `det_method` | `Semi-automatic extraction` (19), `Not Applicable` (3), `Photo-interpretation` (2) |
| `damage_gra` | `Possibly damaged` (24) |
| `obj_type` | `211-Highways, Streets and Roads` (13), `212-Railways` (11) |
| `info` | `21124-Cart Track` (13), `2121-Long-distance railways` (11) |
| `dmg_src_name` | `GeoEye-1` (22), `WorldView-2` (2) |
| `or_src_name` | `Open Street Map` (24) |

## Provenance

From the EMS Rapid Mapping API record of EMSR752 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR752_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR752_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr752/emsr752-transportation/collection.json).
