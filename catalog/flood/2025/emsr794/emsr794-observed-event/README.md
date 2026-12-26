# EMSR794 Flood in Madrid, Toledo and Guadalajara Provinces, Spain: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`, `maximumFloodExtentA`) of the Copernicus EMS Rapid Mapping activation [EMSR794](https://mapping.emergency.copernicus.eu/activations/EMSR794/), Flood in Madrid, Toledo and Guadalajara Provinces, Spain (Flood, Spain): 9,452 features from 5 product package(s), AOI 01 Talavera de la Reina, 02 Guadalajara. Rows by `source_layer`: floodDepthA (8,092), observedEventA (1,231), maximumFloodExtentA (129). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR794. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR794] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr794-observed-event.parquet` (GeoParquet), `emsr794-observed-event.pmtiles` (tiles, layer `emsr794-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `value`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (8,092), `observedEventA` (1,231), `maximumFloodExtentA` (129) |
| `product_type` | `DEL` (8,753), `FEP` (699) |
| `event_type` | `<null>` (8,092), `5-Flood` (1,360) |
| `obj_desc` | `Estimated Flood Depth` (8,092), `Riverine flood` (696), `Flash flood` (664) |
| `notation` | `<null>` (8,092), `Flooded area` (1,231), `Maximum flood extent` (129) |
| `det_method` | `Semi-automatic extraction` (9,452) |
| `dmg_src_name` | `Not Applicable` (6,021), `ICEYE` (2,336), `Sentinel-1` (699), `PAZ-1` (396) |
| `value` | `0.50 - 1.00` (3,905), `Below 0.50` (2,043), `1.00 - 2.00` (1,627), `<null>` (1,360) |

## Provenance

From the EMS Rapid Mapping API record of EMSR794 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR794_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR794_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1
- `EMSR794_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR794_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR794_AOI02_FEP_PRODUCT_v1.zip`: AOI 02, First Estimate, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr794/emsr794-observed-event/collection.json).
