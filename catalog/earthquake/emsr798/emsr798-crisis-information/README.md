# EMSR798 Earthquakes in Myanmar: ancillary crisis information

The ancillary crisis information layers (`ancillaryCrisisInfoP`) of the Copernicus EMS Rapid Mapping activation [EMSR798](https://mapping.emergency.copernicus.eu/activations/EMSR798/), Earthquakes in Myanmar (Earthquake, Myanmar): 19 features from 4 product package(s), AOI 04 Lamaing, 13 Thazi, 15 Pyinmana, 43 Thaeinn. Rows by `obj_desc`: Blocked road / interruption (19). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR798. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR798] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr798-crisis-information.parquet` (GeoParquet), `emsr798-crisis-information.pmtiles` (tiles, layer `emsr798-crisis-information`), `styles/default.json`.

## Columns

29 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `obj_desc`, `elem_count`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `ancillaryCrisisInfoP` (19) |
| `product_type` | `GRA` (19) |
| `obj_desc` | `Blocked road / interruption` (19) |
| `notation` | `Not Applicable` (19) |
| `det_method` | `Photo-interpretation` (19) |
| `obj_type` | `Physical Barrier` (19) |
| `dmg_src_name` | `Pleiades-1A-1B` (13), `WorldView-2` (4), `Pleiades Neo` (2) |
| `or_src_name` | `Pleiades-1A-1B` (13), `WorldView-2` (4), `Pleiades Neo` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR798 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR798_AOI04_GRA_PRODUCT_v2.zip`: AOI 04, Grading, first product, version 2
- `EMSR798_AOI13_GRA_PRODUCT_v1.zip`: AOI 13, Grading, first product, version 1
- `EMSR798_AOI15_GRA_PRODUCT_v1.zip`: AOI 15, Grading, first product, version 1
- `EMSR798_AOI43_GRA_PRODUCT_v1.zip`: AOI 43, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr798/emsr798-crisis-information/collection.json).
