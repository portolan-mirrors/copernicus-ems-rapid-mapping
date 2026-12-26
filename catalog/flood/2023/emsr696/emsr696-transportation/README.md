# EMSR696 Flood in Libya: transportation

The transportation layers (`transportationL`, `transportationP`, `transportationA`) of the Copernicus EMS Rapid Mapping activation [EMSR696](https://mapping.emergency.copernicus.eu/activations/EMSR696/), Flood in Libya (Flood, Libya): 1,749 features from 6 product package(s), AOI 01 Derna, 02 Benghazi, 03 Al Marj, 04 Al Bayda, 05 Shahat, 07 Susah. Rows by `damage_gra`: Possibly damaged (1,271), Damaged (254), Destroyed (224). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR696. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR696] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr696-transportation.parquet` (GeoParquet), `emsr696-transportation.pmtiles` (tiles, layer `emsr696-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (1,742), `transportationP` (6), `transportationA` (1) |
| `product_type` | `GRA` (1,749) |
| `notation` | `Not Applicable` (1,749) |
| `det_method` | `Photo-interpretation` (1,749) |
| `damage_gra` | `Possibly damaged` (1,271), `Damaged` (254), `Destroyed` (224) |
| `obj_type` | `211-Highways, Streets and Roads` (1,721), `214-Bridges, Elevated Highways, Tunnels and Subways` (25), `212-Railways` (2), `215-Harbours, waterways, dams and other waterworks` (1) |
| `info` | `21122-Local Road` (1,588), `21120-Primary Road` (41), `2111-Highways` (39), `21124-Cart Track` (31) |
| `dmg_src_name` | `Pleiades-1A-1B` (824), `GeoEye-1` (464), `WorldView-2` (460), `Other` (1) |
| `or_src_name` | `Open Street Map` (1,595), `WorldView-2` (75), `Not Applicable` (48), `Pleiades-1A-1B` (18) |

## Provenance

From the EMS Rapid Mapping API record of EMSR696 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR696_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR696_AOI02_GRA_PRODUCT_v2.zip`: AOI 02, Grading, first product, version 2
- `EMSR696_AOI03_GRA_PRODUCT_v2.zip`: AOI 03, Grading, first product, version 2
- `EMSR696_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR696_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR696_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr696/emsr696-transportation/collection.json).
