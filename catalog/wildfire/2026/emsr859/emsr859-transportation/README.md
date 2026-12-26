# EMSR859 Wildfires in the Biobio and Nuble Regions, Chile: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR859](https://mapping.emergency.copernicus.eu/activations/EMSR859/), Wildfires in the Biobio and Nuble Regions, Chile (Wildfire, Chile): 14,663 features from 4 product package(s), AOI 01 San Rosendo, 02 Chiguaihue, 03 Santa Barbara, 04 Conception. Rows by `damage_gra`: No visible damage (14,629), Not Analysed (34). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR859. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR859] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr859-transportation.parquet` (GeoParquet), `emsr859-transportation.pmtiles` (tiles, layer `emsr859-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (14,663) |
| `product_type` | `GRA` (14,663) |
| `notation` | `Not Applicable` (14,663) |
| `det_method` | `Photo-interpretation` (14,663) |
| `damage_gra` | `No visible damage` (14,629), `Not Analysed` (34) |
| `obj_type` | `211-Highways, Streets and Roads` (14,482), `212-Railways` (181) |
| `info` | `21122-Local Road` (7,361), `21124-Cart Track` (4,977), `21120-Primary Road` (1,023), `2111-Highways` (765) |
| `dmg_src_name` | `SPOT-6-7` (11,490), `PlanetScope` (1,925), `Pleiades-1A-1B` (1,248) |
| `or_src_name` | `ESRI World Imagery` (9,848), `Open Street Map` (4,815) |

## Provenance

From the EMS Rapid Mapping API record of EMSR859 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR859_AOI01_GRA_PRODUCT_v3.zip`: AOI 01, Grading, first product, version 3
- `EMSR859_AOI02_GRA_PRODUCT_v3.zip`: AOI 02, Grading, first product, version 3
- `EMSR859_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR859_AOI04_GRA_PRODUCT_v2.zip`: AOI 04, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr859/emsr859-transportation/collection.json).
