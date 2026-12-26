# EMSR741 Oil Spill in Manila Bay, Philippines: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR741](https://mapping.emergency.copernicus.eu/activations/EMSR741/), Oil Spill in Manila Bay, Philippines (Other, Philippines): 72 features from 4 product package(s), AOI 01 Manila Bay. Rows by `notation`: Oil Spill (72). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR741. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR741] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr741-observed-event.parquet` (GeoParquet), `emsr741-observed-event.pmtiles` (tiles, layer `emsr741-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (72) |
| `product_type` | `DEL` (72) |
| `event_type` | `998-Other` (72) |
| `obj_desc` | `Other` (72) |
| `notation` | `Oil Spill` (72) |
| `det_method` | `Photo-interpretation` (72) |
| `dmg_src_name` | `Sentinel-1` (37), `TerraSAR-X` (17), `PAZ-1` (14), `RADARSAT-2` (4) |

## Provenance

From the EMS Rapid Mapping API record of EMSR741 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR741_AOI01_DEL_MONIT01_v4.zip`: AOI 01, Delineation, monitoring 1, version 4
- `EMSR741_AOI01_DEL_MONIT02_v3.zip`: AOI 01, Delineation, monitoring 2, version 3
- `EMSR741_AOI01_DEL_MONIT05_v1.zip`: AOI 01, Delineation, monitoring 5, version 1
- `EMSR741_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/other/emsr741/emsr741-observed-event/collection.json).
