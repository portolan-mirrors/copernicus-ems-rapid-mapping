# EMSR695 Earthquake in Marrakesh-Safi Region, Morocco: ancillary crisis information

The ancillary crisis information layers (`ancillaryCrisisInfoP`) of the Copernicus EMS Rapid Mapping activation [EMSR695](https://mapping.emergency.copernicus.eu/activations/EMSR695/), Earthquake in Marrakesh-Safi Region, Morocco (Earthquake, Morocco): 70 features from 4 product package(s), AOI 02 Amizmiz, 03 Asni, 07 Talat-NYaaqoub, 08 Tahnaout. Rows by `obj_desc`: Temporary camp (67), Blocked road / interruption (3). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR695. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR695] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr695-crisis-information.parquet` (GeoParquet), `emsr695-crisis-information.pmtiles` (tiles, layer `emsr695-crisis-information`), `styles/default.json`.

## Columns

29 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `obj_desc`, `elem_count`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `ancillaryCrisisInfoP` (70) |
| `product_type` | `GRA` (70) |
| `obj_desc` | `Temporary camp` (67), `Blocked road / interruption` (3) |
| `notation` | `Not Applicable` (70) |
| `det_method` | `Photo-interpretation` (70) |
| `obj_type` | `Camp` (67), `Physical Barrier` (3) |
| `dmg_src_name` | `WorldView-3` (56), `Other` (9), `Pleiades-1A-1B` (5) |
| `or_src_name` | `WorldView-3` (53), `Other` (9), `Pleiades-1A-1B` (5), `Not Applicable` (3) |

## Provenance

From the EMS Rapid Mapping API record of EMSR695 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR695_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR695_AOI03_GRA_PRODUCT_v4.zip`: AOI 03, Grading, first product, version 4
- `EMSR695_AOI07_GRA_PRODUCT_v2.zip`: AOI 07, Grading, first product, version 2
- `EMSR695_AOI08_GRA_PRODUCT_v2.zip`: AOI 08, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr695/emsr695-crisis-information/collection.json).
