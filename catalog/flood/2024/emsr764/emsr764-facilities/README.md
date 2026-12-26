# EMSR764 Flood in Lower Austria, Austria: facilities

The facilities layers (`facilitiesA`, `facilitiesL`) of the Copernicus EMS Rapid Mapping activation [EMSR764](https://mapping.emergency.copernicus.eu/activations/EMSR764/), Flood in Lower Austria, Austria (Flood, Austria): 22 features from 2 product package(s), AOI 01 Mank, 02 Lilienfeld. Rows by `damage_gra`: Possibly damaged (11), Damaged (10), Destroyed (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR764. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR764] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr764-facilities.parquet` (GeoParquet), `emsr764-facilities.pmtiles` (tiles, layer `emsr764-facilities`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesA` (21), `facilitiesL` (1) |
| `product_type` | `GRA` (22) |
| `notation` | `Not Applicable` (22) |
| `det_method` | `Photo-interpretation` (22) |
| `damage_gra` | `Possibly damaged` (11), `Damaged` (10), `Destroyed` (1) |
| `obj_type` | `24-Other Civil Engineering Works` (21), `215-Harbours, waterways, dams and other waterworks` (1) |
| `info` | `2411-Sports grounds` (12), `2412-Other sport and recreation constructions` (9), `2152-Dams` (1) |
| `dmg_src_name` | `WorldView-3` (22) |
| `or_src_name` | `Open Street Map` (22) |

## Provenance

From the EMS Rapid Mapping API record of EMSR764 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR764_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR764_AOI02_GRA_PRODUCT_v2.zip`: AOI 02, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr764/emsr764-facilities/collection.json).
