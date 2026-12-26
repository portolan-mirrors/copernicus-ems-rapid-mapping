# EMSR916 Earthquake in Colombia: ancillary crisis information

The ancillary crisis information layers (`ancillaryCrisisInfoP`) of the Copernicus EMS Rapid Mapping activation [EMSR916](https://mapping.emergency.copernicus.eu/activations/EMSR916/), Earthquake in Colombia (Earthquake, Colombia): 13 features from 2 product package(s), AOI 02 Pereira, 04 Quibdo Centre. Rows by `obj_desc`: Blocked road / interruption (13). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR916. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR916] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr916-crisis-information.parquet` (GeoParquet), `emsr916-crisis-information.pmtiles` (tiles, layer `emsr916-crisis-information`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `obj_desc`, `elem_count`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `ancillaryCrisisInfoP` (13) |
| `product_type` | `GRA` (13) |
| `obj_desc` | `Blocked road / interruption` (13) |
| `notation` | `Not Applicable` (13) |
| `det_method` | `Photo-interpretation` (13) |
| `obj_type` | `Physical Barrier` (13) |
| `dmg_src_name` | `Pleiades-1A-1B` (11), `Pleiades Neo` (2) |
| `or_src_name` | `Pleiades-1A-1B` (11), `Pleiades Neo` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR916 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR916_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR916_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr916/emsr916-crisis-information/collection.json).
