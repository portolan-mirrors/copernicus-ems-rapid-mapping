# EMSR835 Wildfire in Ipeiros, Greece: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR835](https://mapping.emergency.copernicus.eu/activations/EMSR835/), Wildfire in Ipeiros, Greece (Wildfire, Greece): 2,353 features from 4 product package(s), AOI 01 Gymnotopos. Rows by `notation`: Burnt area (2,264), Active Flames (51), Fire Fronts (38). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR835. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR835] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr835-observed-event.parquet` (GeoParquet), `emsr835-observed-event.pmtiles` (tiles, layer `emsr835-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (2,264), `observedEventP` (51), `observedEventL` (38) |
| `product_type` | `DEL` (2,338), `FEP` (15) |
| `event_type` | `8-Wildfire` (2,353) |
| `obj_desc` | `Forest Fire` (2,353) |
| `notation` | `Burnt area` (2,264), `Active Flames` (51), `Fire Fronts` (38) |
| `det_method` | `Semi-automatic extraction` (2,264), `Photo-interpretation` (89) |
| `dmg_src_name` | `GeoEye-1` (919), `SPOT-6-7` (869), `WorldView-2` (550), `PlanetScope` (15) |

## Provenance

From the EMS Rapid Mapping API record of EMSR835 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR835_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR835_AOI01_DEL_MONIT02_v2.zip`: AOI 01, Delineation, monitoring 2, version 2
- `EMSR835_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR835_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr835/emsr835-observed-event/collection.json).
