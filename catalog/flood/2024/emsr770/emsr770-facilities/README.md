# EMSR770 Flood in Bosnia and Herzegovina: facilities

The facilities layers (`facilitiesA`) of the Copernicus EMS Rapid Mapping activation [EMSR770](https://mapping.emergency.copernicus.eu/activations/EMSR770/), Flood in Bosnia and Herzegovina (Flood, Bosnia and Herzegovina): 3 features from 2 product package(s), AOI 02 Jablanica, 03 Bakovici. Rows by `damage_gra`: Possibly damaged (2), Damaged (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR770. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR770] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr770-facilities.parquet` (GeoParquet), `emsr770-facilities.pmtiles` (tiles, layer `emsr770-facilities`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesA` (3) |
| `product_type` | `GRA` (3) |
| `notation` | `Not Applicable` (3) |
| `det_method` | `Photo-interpretation` (3) |
| `damage_gra` | `Possibly damaged` (2), `Damaged` (1) |
| `obj_type` | `24-Other Civil Engineering Works` (2), `23-Complex Constructions on Industrial Sites` (1) |
| `info` | `2420-Dump site` (1), `2301-Constructions for mining or extraction` (1), `2411-Sports grounds` (1) |
| `dmg_src_name` | `Pleiades-1A-1B` (2), `SPOT-6-7` (1) |
| `or_src_name` | `Open Street Map` (3) |

## Provenance

From the EMS Rapid Mapping API record of EMSR770 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR770_AOI02_GRA_MONIT02_v2.zip`: AOI 02, Grading, monitoring 2, version 2
- `EMSR770_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr770/emsr770-facilities/collection.json).
