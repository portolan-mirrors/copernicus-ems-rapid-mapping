# EMSR839 Earthquake in Afghanistan: ancillary crisis information

The ancillary crisis information layers (`ancillaryCrisisInfoP`) of the Copernicus EMS Rapid Mapping activation [EMSR839](https://mapping.emergency.copernicus.eu/activations/EMSR839/), Earthquake in Afghanistan (Earthquake, Afghanistan): 1,846 features from 6 product package(s), AOI 07 Bamba Kot, 09 Garangal, 10 Asadabad, 11 Chapa Dara, 12 Surdan park. Rows by `obj_desc`: Temporary camp (1,846). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR839. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR839] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr839-crisis-information.parquet` (GeoParquet), `emsr839-crisis-information.pmtiles` (tiles, layer `emsr839-crisis-information`), `styles/default.json`.

## Columns

29 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `obj_desc`, `elem_count`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `ancillaryCrisisInfoP` (1,846) |
| `product_type` | `GRA` (1,846) |
| `obj_desc` | `Temporary camp` (1,846) |
| `notation` | `Not Applicable` (1,846) |
| `det_method` | `Photo-interpretation` (1,846) |
| `obj_type` | `Camp` (1,846) |
| `dmg_src_name` | `WorldView-2` (1,000), `WorldView-3` (669), `Legion` (105), `Pleiades Neo` (72) |
| `or_src_name` | `WorldView-2` (1,000), `WorldView-3` (669), `Legion` (105), `Pleiades Neo` (72) |

## Provenance

From the EMS Rapid Mapping API record of EMSR839 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR839_AOI07_GRA_MONIT01_v2.zip`: AOI 07, Grading, monitoring 1, version 2
- `EMSR839_AOI09_GRA_PRODUCT_v1.zip`: AOI 09, Grading, first product, version 1
- `EMSR839_AOI10_GRA_MONIT01_v1.zip`: AOI 10, Grading, monitoring 1, version 1
- `EMSR839_AOI10_GRA_PRODUCT_v1.zip`: AOI 10, Grading, first product, version 1
- `EMSR839_AOI11_GRA_PRODUCT_v1.zip`: AOI 11, Grading, first product, version 1
- `EMSR839_AOI12_GRA_PRODUCT_v2.zip`: AOI 12, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr839/emsr839-crisis-information/collection.json).
