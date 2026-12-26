# EMSR754 Flood in Viet Nam: ancillary crisis information

The ancillary crisis information layers (`ancillaryCrisisInfoP`) of the Copernicus EMS Rapid Mapping activation [EMSR754](https://mapping.emergency.copernicus.eu/activations/EMSR754/), Flood in Viet Nam (Flood, Viet Nam; event 2024-09-09, activated 2024-09-11): 1 features from 1 product package(s), AOI 01 Co Tiet. Rows by `obj_desc`: Blocked road / interruption (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR754. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR754] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr754-crisis-information.parquet` (GeoParquet), `emsr754-crisis-information.pmtiles` (tiles, layer `emsr754-crisis-information`), `styles/default.json`.

## Columns

28 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `obj_desc`, `elem_count`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `ancillaryCrisisInfoP` (1) |
| `product_type` | `DEL` (1) |
| `obj_desc` | `Blocked road / interruption` (1) |
| `notation` | `Not Applicable` (1) |
| `det_method` | `Photo-interpretation` (1) |
| `obj_type` | `Physical Barrier` (1) |
| `dmg_src_name` | `GeoEye-1` (1) |
| `or_src_name` | `GeoEye-1` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR754 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr754/emsr754-crisis-information/collection.json).
