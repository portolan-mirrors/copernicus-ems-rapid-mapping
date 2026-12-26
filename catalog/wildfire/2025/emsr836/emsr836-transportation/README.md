# EMSR836 Wildfires in Montenegro: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR836](https://mapping.emergency.copernicus.eu/activations/EMSR836/), Wildfires in Montenegro (Wildfire, Montenegro): 4,407 features from 6 product package(s), AOI 01 Podgorica Region, 02 Korita, 03 Dresaj, 04 Danilovgrad North, 05 Rastovac, 06 Canj Kufin. Rows by `damage_gra`: No visible damage (4,353), Possibly damaged (26), Not Analysed (24), and 1 more values (4 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR836. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR836] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr836-transportation.parquet` (GeoParquet), `emsr836-transportation.pmtiles` (tiles, layer `emsr836-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (4,407) |
| `product_type` | `GRA` (4,407) |
| `notation` | `Not Applicable` (4,407) |
| `det_method` | `Photo-interpretation` (4,140), `Not Applicable` (267) |
| `damage_gra` | `No visible damage` (4,353), `Possibly damaged` (26), `Not Analysed` (24), `Damaged` (4) |
| `obj_type` | `211-Highways, Streets and Roads` (4,295), `212-Railways` (112) |
| `info` | `21122-Local Road` (3,147), `21124-Cart Track` (573), `21120-Primary Road` (357), `21121-Secondary Road` (136) |
| `dmg_src_name` | `SPOT-6-7` (3,238), `GeoEye-1` (844), `Legion` (325) |
| `or_src_name` | `Open Street Map` (4,082), `ESRI World Imagery` (325) |

## Provenance

From the EMS Rapid Mapping API record of EMSR836 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR836_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2
- `EMSR836_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR836_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR836_AOI04_GRA_PRODUCT_v2.zip`: AOI 04, Grading, first product, version 2
- `EMSR836_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR836_AOI06_GRA_PRODUCT_v2.zip`: AOI 06, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr836/emsr836-transportation/collection.json).
