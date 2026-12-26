# EMSR841 Flood in Vasternorrland County, Sweden: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `maximumFloodExtentA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR841](https://mapping.emergency.copernicus.eu/activations/EMSR841/), Flood in Vasternorrland County, Sweden (Flood, Sweden): 3,254 features from 4 product package(s), AOI 01 Gottne. Rows by `source_layer`: floodDepthA (1,675), maximumFloodExtentA (862), observedEventA (717). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR841. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR841] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr841-observed-event.parquet` (GeoParquet), `emsr841-observed-event.pmtiles` (tiles, layer `emsr841-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `value`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (1,675), `maximumFloodExtentA` (862), `observedEventA` (717) |
| `product_type` | `DEL` (3,046), `FEP` (208) |
| `event_type` | `<null>` (1,675), `5-Flood` (1,579) |
| `obj_desc` | `Estimated Flood Depth` (1,675), `Riverine flood` (1,579) |
| `notation` | `<null>` (1,675), `Maximum flood extent` (862), `Flooded area` (717) |
| `det_method` | `Semi-automatic extraction` (3,046), `Automatic extraction` (208) |
| `dmg_src_name` | `Not Applicable` (2,537), `ICEYE` (397), `Sentinel-1` (215), `COSMO-SkyMed Second Generation` (105) |
| `value` | `<null>` (1,579), `Below 0.50` (720), `1.00 - 2.00` (323), `0.50 - 1.00` (305) |

## Provenance

From the EMS Rapid Mapping API record of EMSR841 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR841_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR841_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR841_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR841_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr841/emsr841-observed-event/collection.json).
