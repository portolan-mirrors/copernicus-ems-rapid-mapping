# EMSR680 Flood in Slovenia: facilities

The facilities layers (`facilitiesP`, `facilitiesA`) of the Copernicus EMS Rapid Mapping activation [EMSR680](https://mapping.emergency.copernicus.eu/activations/EMSR680/), Flood in Slovenia (Flood, Slovenia): 8 features from 4 product package(s), AOI 06 Luce, 07 Ljubno, 14 Podvolovljek, 15 Prevalje. Rows by `damage_gra`: Damaged (4), Possibly damaged (3), Destroyed (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR680. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR680] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr680-facilities.parquet` (GeoParquet), `emsr680-facilities.pmtiles` (tiles, layer `emsr680-facilities`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesP` (5), `facilitiesA` (3) |
| `product_type` | `GRA` (8) |
| `notation` | `Not Applicable` (8) |
| `det_method` | `Photo-interpretation` (8) |
| `damage_gra` | `Damaged` (4), `Possibly damaged` (3), `Destroyed` (1) |
| `obj_type` | `215-Harbours, waterways, dams and other waterworks` (5), `24-Other Civil Engineering Works` (3) |
| `info` | `2152-Dams` (5), `2411-Sports grounds` (2), `2412-Other sport and recreation constructions` (1) |
| `dmg_src_name` | `Pleiades-1A-1B` (4), `Aerial Imagery` (4) |
| `or_src_name` | `Open Street Map` (3), `SPOT-6-7` (3), `Aerial Imagery` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR680 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR680_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1
- `EMSR680_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1
- `EMSR680_AOI14_GRA_PRODUCT_v2.zip`: AOI 14, Grading, first product, version 2
- `EMSR680_AOI15_GRA_PRODUCT_v2.zip`: AOI 15, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr680/emsr680-facilities/collection.json).
