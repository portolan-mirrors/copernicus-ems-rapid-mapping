# EMSR858 Flood in  Southern Italy: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR858](https://mapping.emergency.copernicus.eu/activations/EMSR858/), Flood in  Southern Italy (Flood, Italy): 5,483 features from 4 product package(s), AOI 08 Muravera, 10 Orosei, 12 Capo Comino, 14 Capoterra. Rows by `damage_gra`: No visible damage (4,946), Not Analysed (456), Possibly damaged (54), and 2 more values (27 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR858. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR858] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr858-transportation.parquet` (GeoParquet), `emsr858-transportation.pmtiles` (tiles, layer `emsr858-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (5,483) |
| `product_type` | `GRA` (5,483) |
| `notation` | `Not Applicable` (5,483) |
| `det_method` | `Photo-interpretation` (5,073), `Not Applicable` (410) |
| `damage_gra` | `No visible damage` (4,946), `Not Analysed` (456), `Possibly damaged` (54), `Damaged` (23) |
| `obj_type` | `211-Highways, Streets and Roads` (5,483) |
| `info` | `21122-Local Road` (2,949), `21124-Cart Track` (1,999), `21120-Primary Road` (323), `21121-Secondary Road` (171) |
| `dmg_src_name` | `Pleiades-1A-1B` (2,456), `WorldView-2` (1,642), `Pleiades Neo` (973), `Not Applicable` (412) |
| `or_src_name` | `Open Street Map` (5,483) |

## Provenance

From the EMS Rapid Mapping API record of EMSR858 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR858_AOI08_GRA_PRODUCT_v1.zip`: AOI 08, Grading, first product, version 1
- `EMSR858_AOI10_GRA_PRODUCT_v1.zip`: AOI 10, Grading, first product, version 1
- `EMSR858_AOI12_GRA_PRODUCT_v1.zip`: AOI 12, Grading, first product, version 1
- `EMSR858_AOI14_GRA_PRODUCT_v2.zip`: AOI 14, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr858/emsr858-transportation/collection.json).
