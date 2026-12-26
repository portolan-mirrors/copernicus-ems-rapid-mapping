# EMSR791 Snowfall impact in Guria, Georgia: ancillary crisis information

The ancillary crisis information layers (`ancillaryCrisisInfoP`) of the Copernicus EMS Rapid Mapping activation [EMSR791](https://mapping.emergency.copernicus.eu/activations/EMSR791/), Snowfall impact in Guria, Georgia (Other, Georgia; event 2025-02-20, activated 2025-02-27): 291 features from 1 product package(s), AOI 04 Ozurgeti. Rows by `obj_desc`: Blocked road / interruption (291). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR791. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR791] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr791-crisis-information.parquet` (GeoParquet), `emsr791-crisis-information.pmtiles` (tiles, layer `emsr791-crisis-information`), `styles/default.json`.

## Columns

29 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `obj_desc`, `elem_count`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `ancillaryCrisisInfoP` (291) |
| `product_type` | `GRA` (291) |
| `obj_desc` | `Blocked road / interruption` (291) |
| `notation` | `Not Applicable` (291) |
| `det_method` | `Photo-interpretation` (291) |
| `obj_type` | `Physical Barrier` (291) |
| `dmg_src_name` | `GeoEye-1` (291) |
| `or_src_name` | `GeoEye-1` (291) |

## Provenance

From the EMS Rapid Mapping API record of EMSR791 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/other/emsr791/emsr791-crisis-information/collection.json).
