# EMSR814 Earthquake in Guatemala: ancillary crisis information

The ancillary crisis information layers (`ancillaryCrisisInfoP`) of the Copernicus EMS Rapid Mapping activation [EMSR814](https://mapping.emergency.copernicus.eu/activations/EMSR814/), Earthquake in Guatemala (Earthquake, Guatemala): 52 features from 4 product package(s), AOI 03 Santa maria de Jesus, 12 Palin. Rows by `obj_desc`: Blocked road / interruption (52). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR814. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR814] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr814-crisis-information.parquet` (GeoParquet), `emsr814-crisis-information.pmtiles` (tiles, layer `emsr814-crisis-information`), `styles/default.json`.

## Columns

29 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `obj_desc`, `elem_count`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `ancillaryCrisisInfoP` (52) |
| `product_type` | `GRA` (52) |
| `obj_desc` | `Blocked road / interruption` (52) |
| `notation` | `Not Applicable` (52) |
| `det_method` | `Photo-interpretation` (52) |
| `obj_type` | `Physical Barrier` (52) |
| `dmg_src_name` | `Pleiades Neo` (47), `Pleiades-1A-1B` (5) |
| `or_src_name` | `Pleiades Neo` (47), `Pleiades-1A-1B` (5) |

## Provenance

From the EMS Rapid Mapping API record of EMSR814 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR814_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR814_AOI12_GRA_MONIT01_v1.zip`: AOI 12, Grading, monitoring 1, version 1
- `EMSR814_AOI12_GRA_MONIT02_v1.zip`: AOI 12, Grading, monitoring 2, version 1
- `EMSR814_AOI12_GRA_PRODUCT_v2.zip`: AOI 12, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr814/emsr814-crisis-information/collection.json).
