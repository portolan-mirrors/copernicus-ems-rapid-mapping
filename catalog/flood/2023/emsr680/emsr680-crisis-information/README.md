# EMSR680 Flood in Slovenia: ancillary crisis information

The ancillary crisis information layers (`ancillaryCrisisInfoP`) of the Copernicus EMS Rapid Mapping activation [EMSR680](https://mapping.emergency.copernicus.eu/activations/EMSR680/), Flood in Slovenia (Flood, Slovenia): 41 features from 4 product package(s), AOI 07 Ljubno, 13 Dolnja Bistrica, 14 Podvolovljek, 15 Prevalje. Rows by `obj_desc`: Blocked road / interruption (30), Temporary camp (11). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR680. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR680] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr680-crisis-information.parquet` (GeoParquet), `emsr680-crisis-information.pmtiles` (tiles, layer `emsr680-crisis-information`), `styles/default.json`.

## Columns

29 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `obj_desc`, `elem_count`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `ancillaryCrisisInfoP` (41) |
| `product_type` | `GRA` (41) |
| `obj_desc` | `Blocked road / interruption` (30), `Temporary camp` (11) |
| `notation` | `Not Applicable` (41) |
| `det_method` | `Photo-interpretation` (41) |
| `obj_type` | `Physical Barrier` (30), `Camp` (11) |
| `dmg_src_name` | `Pleiades-1A-1B` (19), `Not Applicable` (11), `Aerial Imagery` (11) |
| `or_src_name` | `Aerial Imagery` (22), `Pleiades-1A-1B` (19) |

## Provenance

From the EMS Rapid Mapping API record of EMSR680 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR680_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1
- `EMSR680_AOI13_GRA_PRODUCT_v1.zip`: AOI 13, Grading, first product, version 1
- `EMSR680_AOI14_GRA_PRODUCT_v2.zip`: AOI 14, Grading, first product, version 2
- `EMSR680_AOI15_GRA_PRODUCT_v2.zip`: AOI 15, Grading, first product, version 2

Not mirrored (the backend answered an error): `EMSR680_AOI08_DEL_PRODUCT_v1.zip`.

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr680/emsr680-crisis-information/collection.json).
