# EMSR725 Flood in Sweden: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`, `maximumFloodExtentA`) of the Copernicus EMS Rapid Mapping activation [EMSR725](https://mapping.emergency.copernicus.eu/activations/EMSR725/), Flood in Sweden (Flood, Sweden): 9,933 features from 5 product package(s), AOI 03 Overtornea, 04 Overkalix. Rows by `source_layer`: floodDepthA (9,583), observedEventA (305), maximumFloodExtentA (45). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR725. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR725] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr725-observed-event.parquet` (GeoParquet), `emsr725-observed-event.pmtiles` (tiles, layer `emsr725-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (9,583), `observedEventA` (305), `maximumFloodExtentA` (45) |
| `product_type` | `DEL` (9,789), `FEP` (144) |
| `event_type` | `<null>` (9,583), `5-Flood` (350) |
| `obj_desc` | `Estimated Flood Depth` (9,583), `Riverine flood` (350) |
| `notation` | `<null>` (9,583), `Flooded area` (305), `Maximum flood extent` (45) |
| `det_method` | `Semi-automatic extraction` (9,933) |
| `dmg_src_name` | `Not Applicable` (9,628), `Sentinel-1` (144), `PAZ-1` (100), `TerraSAR-X` (61) |
| `value` | `0.50 - 1.00` (5,445), `Below 0.50` (2,328), `1.00 - 2.00` (1,675), `<null>` (350) |

## Provenance

From the EMS Rapid Mapping API record of EMSR725 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR725_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1
- `EMSR725_AOI03_FEP_PRODUCT_v1.zip`: AOI 03, First Estimate, first product, version 1
- `EMSR725_AOI04_DEL_MONIT01_v1.zip`: AOI 04, Delineation, monitoring 1, version 1
- `EMSR725_AOI04_DEL_PRODUCT_v1.zip`: AOI 04, Delineation, first product, version 1
- `EMSR725_AOI04_FEP_PRODUCT_v1.zip`: AOI 04, First Estimate, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr725/emsr725-observed-event/collection.json).
