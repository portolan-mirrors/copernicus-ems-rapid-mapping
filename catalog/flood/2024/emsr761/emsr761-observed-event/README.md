# EMSR761 Flood in Dresden, Germany: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`, `maximumFloodExtentA`) of the Copernicus EMS Rapid Mapping activation [EMSR761](https://mapping.emergency.copernicus.eu/activations/EMSR761/), Flood in Dresden, Germany (Flood, Germany): 2,968 features from 3 product package(s), AOI 01 Dresden. Rows by `source_layer`: floodDepthA (2,475), observedEventA (315), maximumFloodExtentA (178). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR761. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR761] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr761-observed-event.parquet` (GeoParquet), `emsr761-observed-event.pmtiles` (tiles, layer `emsr761-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (2,475), `observedEventA` (315), `maximumFloodExtentA` (178) |
| `product_type` | `DEL` (2,968) |
| `event_type` | `<null>` (2,475), `5-Flood` (493) |
| `obj_desc` | `Estimated Flood Depth` (2,475), `Riverine flood` (493) |
| `notation` | `<null>` (2,475), `Flooded area` (296), `Maximum flood extent` (178), `Flood trace` (19) |
| `det_method` | `Semi-automatic extraction` (2,968) |
| `dmg_src_name` | `Not Applicable` (1,559), `COSMO-SkyMed Second Generation` (1,318), `WorldView-2` (61), `PAZ-1` (30) |
| `value` | `4.00 - 6.00` (771), `Below 0.50` (705), `<null>` (493), `0.50 - 1.00` (453) |

## Provenance

From the EMS Rapid Mapping API record of EMSR761 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR761_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR761_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR761_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr761/emsr761-observed-event/collection.json).
