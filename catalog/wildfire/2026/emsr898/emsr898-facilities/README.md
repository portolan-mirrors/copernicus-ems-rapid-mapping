# EMSR898 Wildfire in La Mierla, Spain: facilities

The facilities layers (`facilitiesL`, `facilitiesA`) of the Copernicus EMS Rapid Mapping activation [EMSR898](https://mapping.emergency.copernicus.eu/activations/EMSR898/), Wildfire in La Mierla, Spain (Wildfire, Spain): 10 features from 2 product package(s), AOI 01 La Mierla, 02 Selas. Rows by `damage_gra`: Possibly damaged (10). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR898. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR898] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr898-facilities.parquet` (GeoParquet), `emsr898-facilities.pmtiles` (tiles, layer `emsr898-facilities`), `styles/default.json`.

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesL` (7), `facilitiesA` (3) |
| `product_type` | `GRA` (10) |
| `notation` | `Not Applicable` (10) |
| `det_method` | `Photo-interpretation` (7), `Not Applicable` (3) |
| `damage_gra` | `Possibly damaged` (10) |
| `obj_type` | `22-Pipelines, Communication and Electricity Lines` (7), `23-Complex Constructions on Industrial Sites` (2), `24-Other Civil Engineering Works` (1) |
| `info` | `2214-Long-distance electricity lines` (6), `2301-Constructions for mining or extraction` (2), `2411-Sports grounds` (1), `2224-Local electricity and telecommunication cables` (1) |
| `dmg_src_name` | `Legion` (10) |
| `or_src_name` | `Open Street Map` (10) |

## Provenance

From the EMS Rapid Mapping API record of EMSR898 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR898_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR898_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr898/emsr898-facilities/collection.json).
