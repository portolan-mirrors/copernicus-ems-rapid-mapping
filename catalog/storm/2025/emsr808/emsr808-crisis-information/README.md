# EMSR808 Storm in Gironde Coast, France: ancillary crisis information

The ancillary crisis information layers (`ancillaryCrisisInfoP`, `ancillaryCrisisInfoA`) of the Copernicus EMS Rapid Mapping activation [EMSR808](https://mapping.emergency.copernicus.eu/activations/EMSR808/), Storm in Gironde Coast, France (Storm, France): 264 features from 5 product package(s), AOI 01 Lacanau, 03 Carcans, 04 Sainte Helene, 05 Le Porge, 07 Gujan Mestras. Rows by `obj_desc`: Blocked road / interruption (264). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR808. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR808] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr808-crisis-information.parquet` (GeoParquet), `emsr808-crisis-information.pmtiles` (tiles, layer `emsr808-crisis-information`), `styles/default.json`.

## Columns

29 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `obj_desc`, `elem_count`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `cd_value`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `ancillaryCrisisInfoP` (260), `ancillaryCrisisInfoA` (4) |
| `product_type` | `GRA` (257), `DEL` (7) |
| `obj_desc` | `Blocked road / interruption` (264) |
| `notation` | `Not Applicable` (264) |
| `det_method` | `Photo-interpretation` (264) |
| `obj_type` | `Physical Barrier` (264) |
| `dmg_src_name` | `Pleiades Neo` (188), `Legion` (45), `GeoEye-1` (24), `SPOT-6-7` (7) |
| `or_src_name` | `Pleiades Neo` (188), `Legion` (45), `GeoEye-1` (24), `SPOT-6-7` (7) |

## Provenance

From the EMS Rapid Mapping API record of EMSR808 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR808_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR808_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR808_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR808_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR808_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr808/emsr808-crisis-information/collection.json).
