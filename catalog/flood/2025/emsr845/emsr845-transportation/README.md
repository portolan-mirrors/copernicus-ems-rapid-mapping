# EMSR845 Flood in Mexico: transportation

The transportation layers (`transportationL`, `transportationA`) of the Copernicus EMS Rapid Mapping activation [EMSR845](https://mapping.emergency.copernicus.eu/activations/EMSR845/), Flood in Mexico (Flood, Mexico): 11,444 features from 3 product package(s), AOI 02 Cazones de Herrera, 03 Poza Rica, 05 Nuevo Necaxa. Rows by `damage_gra`: No visible damage (9,451), Not Analysed (1,772), Possibly damaged (204), and 2 more values (17 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR845. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR845] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr845-transportation.parquet` (GeoParquet), `emsr845-transportation.pmtiles` (tiles, layer `emsr845-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (11,442), `transportationA` (2) |
| `product_type` | `GRA` (11,444) |
| `notation` | `Not Applicable` (11,444) |
| `det_method` | `Photo-interpretation` (9,796), `Not Applicable` (1,648) |
| `damage_gra` | `No visible damage` (9,451), `Not Analysed` (1,772), `Possibly damaged` (204), `Damaged` (10) |
| `obj_type` | `211-Highways, Streets and Roads` (11,440), `213-Airfield` (3), `212-Railways` (1) |
| `info` | `21122-Local Road` (9,922), `21124-Cart Track` (884), `21121-Secondary Road` (360), `21120-Primary Road` (208) |
| `dmg_src_name` | `GeoEye-1` (6,730), `Legion` (4,714) |
| `or_src_name` | `Open Street Map` (11,444) |

## Provenance

From the EMS Rapid Mapping API record of EMSR845 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR845_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR845_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR845_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr845/emsr845-transportation/collection.json).
