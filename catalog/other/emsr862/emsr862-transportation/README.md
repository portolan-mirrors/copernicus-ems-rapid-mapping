# EMSR862 Olympic Winter Games in Italy: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR862](https://mapping.emergency.copernicus.eu/activations/EMSR862/), Olympic Winter Games in Italy (Other, Italy): 7,148 features from 4 product package(s), AOI 01 Bormio, 02 Tirano, 03 Lecco, 04 Santa Giulia. Rows by `source_layer`: transportationL (7,148). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR862. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR862] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr862-transportation.parquet` (GeoParquet), `emsr862-transportation.pmtiles` (tiles, layer `emsr862-transportation`), `styles/default.json`.

## Columns

30 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (7,148) |
| `product_type` | `REF` (7,148) |
| `notation` | `Not Applicable` (7,148) |
| `det_method` | `Not Applicable` (7,109), `Photo-interpretation` (39) |
| `obj_type` | `211-Highways, Streets and Roads` (6,458), `212-Railways` (660), `213-Airfield` (26), `214-Bridges, Elevated Highways, Tunnels and Subways` (4) |
| `info` | `21122-Local Road` (4,132), `21124-Cart Track` (1,348), `2121-Long-distance railways` (456), `2111-Highways` (365) |
| `dmg_src_name` | `Not Applicable` (7,148) |
| `or_src_name` | `Open Street Map` (7,070), `Legion` (76), `WorldView-3` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR862 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR862_AOI01_REF_PRODUCT_v1.zip`: AOI 01, Reference, first product, version 1
- `EMSR862_AOI02_REF_PRODUCT_v2.zip`: AOI 02, Reference, first product, version 2
- `EMSR862_AOI03_REF_PRODUCT_v1.zip`: AOI 03, Reference, first product, version 1
- `EMSR862_AOI04_REF_PRODUCT_v2.zip`: AOI 04, Reference, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/other/emsr862/emsr862-transportation/collection.json).
