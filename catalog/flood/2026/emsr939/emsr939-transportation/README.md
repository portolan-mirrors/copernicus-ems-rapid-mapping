# EMSR939 Flood in Manabi, Ecuador: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR939](https://mapping.emergency.copernicus.eu/activations/EMSR939/), Flood in Manabi, Ecuador (Flood, Ecuador): 2,034 features from 2 product package(s), AOI 01 San Vicente. Rows by `damage_gra`: No visible damage (939), Not Analysed (703), Destroyed (258), and 2 more values (134 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR939. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR939] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr939-transportation.parquet` (GeoParquet), `emsr939-transportation.pmtiles` (tiles, layer `emsr939-transportation`), `styles/default.json`.

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (2,034) |
| `product_type` | `GRA` (2,034) |
| `notation` | `Not Applicable` (2,034) |
| `det_method` | `Photo-interpretation` (2,034) |
| `damage_gra` | `No visible damage` (939), `Not Analysed` (703), `Destroyed` (258), `Damaged` (87) |
| `obj_type` | `211-Highways, Streets and Roads` (2,025), `213-Airfield` (7), `215-Harbours, waterways, dams and other waterworks ` (ends with U+00A0) (2) |
| `info` | `21122-Local Road` (1,105), `21124-Cart Track` (789), `2111-Highways` (86), `21120-Primary Road` (45) |
| `dmg_src_name` | `Pleiades Neo` (1,243), `WorldView-3` (791) |
| `or_src_name` | `Open Street Map` (2,034) |

## Provenance

From the EMS Rapid Mapping API record of EMSR939 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR939_AOI01_GRA_MONIT01_v1.zip`: AOI 01, Grading, monitoring 1, version 1
- `EMSR939_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr939/emsr939-transportation/collection.json).
