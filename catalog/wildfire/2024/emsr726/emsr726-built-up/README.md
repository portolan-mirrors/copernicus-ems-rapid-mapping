# EMSR726 Forest Fires in Toledo District, Belize: built-up areas and damage

The built-up areas and damage layers (`builtUpA`) of the Copernicus EMS Rapid Mapping activation [EMSR726](https://mapping.emergency.copernicus.eu/activations/EMSR726/), Forest Fires in Toledo District, Belize (Wildfire, Belize): 97 features from 2 product package(s), AOI 02 San Pedro Columbia, 04 Otoxha. Rows by `damage_gra`: Possibly damaged (92), Damaged (4), Destroyed (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR726. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR726] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr726-built-up.parquet` (GeoParquet), `emsr726-built-up.pmtiles` (tiles, layer `emsr726-built-up`), `styles/default.json`.

## Columns

32 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `real`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `builtUpA` (97) |
| `product_type` | `GRA` (97) |
| `notation` | `Building block` (55), `Not Applicable` (38), `Built up area` (3), `Building footprint` (1) |
| `det_method` | `Not Applicable` (54), `Photo-interpretation` (43) |
| `damage_gra` | `Possibly damaged` (92), `Damaged` (4), `Destroyed` (1) |
| `obj_type` | `11-Residential Buildings` (88), `12-Non-residential Buildings` (9) |
| `info` | `997-Not Applicable` (96), `1252-Reservoirs, silos and warehouses` (1) |
| `dmg_src_name` | `WorldView-3` (54), `SPOT-6-7` (43) |
| `or_src_name` | `Open Street Map` (90), `Sentinel-2` (7) |

## Provenance

From the EMS Rapid Mapping API record of EMSR726 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR726_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR726_AOI04_GRA_PRODUCT_v2.zip`: AOI 04, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr726/emsr726-built-up/collection.json).
