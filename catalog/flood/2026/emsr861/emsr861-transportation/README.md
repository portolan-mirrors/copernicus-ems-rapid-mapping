# EMSR861 Storm Kristin and Flooding in Central Portugal, Galicia and Andalusia, Spain: transportation

The transportation layers (`transportationL`, `transportationP`) of the Copernicus EMS Rapid Mapping activation [EMSR861](https://mapping.emergency.copernicus.eu/activations/EMSR861/), Storm Kristin and Flooding in Central Portugal, Galicia and Andalusia, Spain (Flood, Spain, Portugal): 681 features from 4 product package(s), AOI 22 Cartajima, 23 Grazalema, 24 Jimera de Libar, 25 Alcala del Valle. Rows by `damage_gra`: No visible damage (630), Possibly damaged (33), Damaged (15), and 2 more values (3 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR861. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR861] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr861-transportation.parquet` (GeoParquet), `emsr861-transportation.pmtiles` (tiles, layer `emsr861-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (680), `transportationP` (1) |
| `product_type` | `GRA` (681) |
| `notation` | `Not Applicable` (681) |
| `det_method` | `Photo-interpretation` (681) |
| `damage_gra` | `No visible damage` (630), `Possibly damaged` (33), `Damaged` (15), `Not Analysed` (2) |
| `obj_type` | `211-Highways, Streets and Roads` (674), `212-Railways` (6), `214-Bridges, Elevated Highways, Tunnels and Subways` (1) |
| `info` | `21122-Local Road` (419), `21124-Cart Track` (235), `21121-Secondary Road` (18), `2121-Long-distance railways` (6) |
| `dmg_src_name` | `Legion` (504), `Pleiades-1A-1B` (177) |
| `or_src_name` | `Open Street Map` (672), `WorldView-3` (6), `Legion` (3) |

## Provenance

From the EMS Rapid Mapping API record of EMSR861 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR861_AOI22_GRA_PRODUCT_v1.zip`: AOI 22, Grading, first product, version 1
- `EMSR861_AOI23_GRA_PRODUCT_v1.zip`: AOI 23, Grading, first product, version 1
- `EMSR861_AOI24_GRA_PRODUCT_v1.zip`: AOI 24, Grading, first product, version 1
- `EMSR861_AOI25_GRA_PRODUCT_v1.zip`: AOI 25, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr861/emsr861-transportation/collection.json).
