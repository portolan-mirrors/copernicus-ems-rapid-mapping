# EMSR756 Flood in South West Poland: facilities

The facilities layers (`facilitiesA`, `facilitiesL`) of the Copernicus EMS Rapid Mapping activation [EMSR756](https://mapping.emergency.copernicus.eu/activations/EMSR756/), Flood in South West Poland (Flood, Poland, Czechia): 42 features from 6 product package(s), AOI 13 Klodzko, 16 Nysa city, 17 Kamieniec Zabkowicki, 19 Stronie Slaskie, 20 Glucholazy. Rows by `damage_gra`: Possibly damaged (31), Destroyed (7), Damaged (4). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR756. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR756] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr756-facilities.parquet` (GeoParquet), `emsr756-facilities.pmtiles` (tiles, layer `emsr756-facilities`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesA` (31), `facilitiesL` (11) |
| `product_type` | `GRA` (42) |
| `notation` | `Not Applicable` (42) |
| `det_method` | `Photo-interpretation` (33), `Not Applicable` (9) |
| `damage_gra` | `Possibly damaged` (31), `Destroyed` (7), `Damaged` (4) |
| `obj_type` | `24-Other Civil Engineering Works` (28), `215-Harbours, waterways, dams and other waterworks` (7), `22-Pipelines, Communication and Electricity Lines` (7) |
| `info` | `2411-Sports grounds` (16), `2412-Other sport and recreation constructions` (10), `2152-Dams` (6), `2224-Local electricity and telecommunication cables` (6) |
| `dmg_src_name` | `GeoEye-1` (24), `WorldView-3` (18) |
| `or_src_name` | `Open Street Map` (40), `ESRI World Imagery` (1), `PlanetScope` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR756 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR756_AOI13_GRA_PRODUCT_v1.zip`: AOI 13, Grading, first product, version 1
- `EMSR756_AOI16_GRA_PRODUCT_v1.zip`: AOI 16, Grading, first product, version 1
- `EMSR756_AOI17_GRA_PRODUCT_v1.zip`: AOI 17, Grading, first product, version 1
- `EMSR756_AOI19_GRA_MONIT01_v1.zip`: AOI 19, Grading, monitoring 1, version 1
- `EMSR756_AOI19_GRA_PRODUCT_v1.zip`: AOI 19, Grading, first product, version 1
- `EMSR756_AOI20_GRA_PRODUCT_v1.zip`: AOI 20, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr756/emsr756-facilities/collection.json).
