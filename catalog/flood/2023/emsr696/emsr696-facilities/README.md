# EMSR696 Flood in Libya: facilities

The facilities layers (`facilitiesA`, `facilitiesL`) of the Copernicus EMS Rapid Mapping activation [EMSR696](https://mapping.emergency.copernicus.eu/activations/EMSR696/), Flood in Libya (Flood, Libya): 41 features from 5 product package(s), AOI 01 Derna, 02 Benghazi, 04 Al Bayda, 05 Shahat, 07 Susah. Rows by `damage_gra`: Possibly damaged (31), Destroyed (7), Damaged (3). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR696. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR696] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr696-facilities.parquet` (GeoParquet), `emsr696-facilities.pmtiles` (tiles, layer `emsr696-facilities`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesA` (33), `facilitiesL` (8) |
| `product_type` | `GRA` (41) |
| `notation` | `Not Applicable` (40), `Storage Depot` (1) |
| `det_method` | `Photo-interpretation` (41) |
| `damage_gra` | `Possibly damaged` (31), `Destroyed` (7), `Damaged` (3) |
| `obj_type` | `24-Other Civil Engineering Works` (28), `22-Pipelines, Communication and Electricity Lines` (7), `215-Harbours, waterways, dams and other waterworks` (4), `23-Complex Constructions on Industrial Sites` (2) |
| `info` | `2411-Sports grounds` (14), `2412-Other sport and recreation constructions` (13), `2214-Long-distance electricity lines` (7), `2152-Dams` (3) |
| `dmg_src_name` | `Pleiades-1A-1B` (28), `GeoEye-1` (10), `WorldView-2` (3) |
| `or_src_name` | `Open Street Map` (30), `Pleiades-1A-1B` (5), `WorldView-2` (3), `ESRI World Imagery` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR696 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR696_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR696_AOI02_GRA_PRODUCT_v2.zip`: AOI 02, Grading, first product, version 2
- `EMSR696_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR696_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR696_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr696/emsr696-facilities/collection.json).
