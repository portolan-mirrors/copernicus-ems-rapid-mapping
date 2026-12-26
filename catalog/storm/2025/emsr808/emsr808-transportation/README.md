# EMSR808 Storm in Gironde Coast, France: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR808](https://mapping.emergency.copernicus.eu/activations/EMSR808/), Storm in Gironde Coast, France (Storm, France): 14,930 features from 4 product package(s), AOI 03 Carcans, 04 Sainte Helene, 05 Le Porge, 07 Gujan Mestras. Rows by `damage_gra`: Not Analysed (13,235), No visible damage (1,695). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR808. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR808] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr808-transportation.parquet` (GeoParquet), `emsr808-transportation.pmtiles` (tiles, layer `emsr808-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (14,930) |
| `product_type` | `GRA` (14,930) |
| `notation` | `Not Applicable` (14,930) |
| `det_method` | `Not Applicable` (13,235), `Photo-interpretation` (1,695) |
| `damage_gra` | `Not Analysed` (13,235), `No visible damage` (1,695) |
| `obj_type` | `211-Highways, Streets and Roads` (14,823), `212-Railways` (70), `213-Airfield` (29), `215-Harbours, waterways, dams and other waterworksÂ ` (ends with U+00A0) (8) |
| `info` | `21122-Local Road` (11,007), `21124-Cart Track` (2,320), `21121-Secondary Road` (1,175), `21120-Primary Road` (223) |
| `dmg_src_name` | `Pleiades Neo` (12,700), `GeoEye-1` (930), `Legion` (765), `Not Applicable` (535) |
| `or_src_name` | `Open Street Map` (14,930) |

## Provenance

From the EMS Rapid Mapping API record of EMSR808 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR808_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR808_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR808_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR808_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr808/emsr808-transportation/collection.json).
