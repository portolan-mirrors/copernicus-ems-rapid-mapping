# EMSR864 Flood in Portugal and Spain: facilities

The facilities layers (`facilitiesA`, `facilitiesL`, `facilitiesP`) of the Copernicus EMS Rapid Mapping activation [EMSR864](https://mapping.emergency.copernicus.eu/activations/EMSR864/), Flood in Portugal and Spain (Flood, Portugal): 312 features from 6 product package(s), AOI 19 Marinha Grande North, 21 Leiria West, 22 Leiria East, 23 Cavalinhos, 24 Porto Do Carro, 25 Barreira. Rows by `damage_gra`: Damaged (290), Possibly damaged (21), Destroyed (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR864. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR864] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr864-facilities.parquet` (GeoParquet), `emsr864-facilities.pmtiles` (tiles, layer `emsr864-facilities`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesA` (290), `facilitiesL` (11), `facilitiesP` (11) |
| `product_type` | `GRA` (312) |
| `notation` | `Not Applicable` (312) |
| `det_method` | `Photo-interpretation` (312) |
| `damage_gra` | `Damaged` (290), `Possibly damaged` (21), `Destroyed` (1) |
| `obj_type` | `23-Complex Constructions on Industrial Sites` (271), `24-Other Civil Engineering Works` (29), `22-Pipelines, Communication and Electricity Lines` (10), `215-Harbours, waterways, dams and other waterworks` (2) |
| `info` | `23022-Power plant constructionsÂ Solar` (267), `242-Other civil engineering works not elsewhere classified` (13), `2412-Other sport and recreation constructions` (12), `2214-Long-distance electricity lines` (8) |
| `dmg_src_name` | `Legion` (312) |
| `or_src_name` | `Legion` (284), `Open Street Map` (22), `ESRI World Imagery` (6) |

## Provenance

From the EMS Rapid Mapping API record of EMSR864 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR864_AOI19_GRA_PRODUCT_v1.zip`: AOI 19, Grading, first product, version 1
- `EMSR864_AOI21_GRA_PRODUCT_v1.zip`: AOI 21, Grading, first product, version 1
- `EMSR864_AOI22_GRA_PRODUCT_v1.zip`: AOI 22, Grading, first product, version 1
- `EMSR864_AOI23_GRA_PRODUCT_v1.zip`: AOI 23, Grading, first product, version 1
- `EMSR864_AOI24_GRA_PRODUCT_v1.zip`: AOI 24, Grading, first product, version 1
- `EMSR864_AOI25_GRA_PRODUCT_v1.zip`: AOI 25, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr864/emsr864-facilities/collection.json).
