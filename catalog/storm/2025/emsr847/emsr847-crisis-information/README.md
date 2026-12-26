# EMSR847 Tropical Cyclone Melissa in the Caribbean: ancillary crisis information

The ancillary crisis information layers (`ancillaryCrisisInfoP`) of the Copernicus EMS Rapid Mapping activation [EMSR847](https://mapping.emergency.copernicus.eu/activations/EMSR847/), Tropical Cyclone Melissa in the Caribbean (Storm, Haiti, Cuba, Jamaica): 18 features from 5 product package(s), AOI 13 Santiago de Cuba, 26 Arlington. Rows by `obj_desc`: Blocked road / interruption (18). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR847. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR847] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr847-crisis-information.parquet` (GeoParquet), `emsr847-crisis-information.pmtiles` (tiles, layer `emsr847-crisis-information`), `styles/default.json`.

## Columns

29 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `obj_desc`, `elem_count`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `ancillaryCrisisInfoP` (18) |
| `product_type` | `GRA` (18) |
| `obj_desc` | `Blocked road / interruption` (18) |
| `notation` | `Not Applicable` (18) |
| `det_method` | `Photo-interpretation` (18) |
| `obj_type` | `Physical Barrier` (18) |
| `dmg_src_name` | `GeoEye-1` (12), `Pleiades Neo` (3), `WorldView-3` (3) |
| `or_src_name` | `GeoEye-1` (12), `Pleiades Neo` (6) |

## Provenance

From the EMS Rapid Mapping API record of EMSR847 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR847_AOI13_GRA_MONIT01_v1.zip`: AOI 13, Grading, monitoring 1, version 1
- `EMSR847_AOI13_GRA_PRODUCT_v1.zip`: AOI 13, Grading, first product, version 1
- `EMSR847_AOI26_GRA_MONIT01_v1.zip`: AOI 26, Grading, monitoring 1, version 1
- `EMSR847_AOI26_GRA_MONIT02_v1.zip`: AOI 26, Grading, monitoring 2, version 1
- `EMSR847_AOI26_GRA_PRODUCT_v1.zip`: AOI 26, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr847/emsr847-crisis-information/collection.json).
