# EMSR676 Wildfire in Aigio, Peloponnese, Greece: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`) of the Copernicus EMS Rapid Mapping activation [EMSR676](https://mapping.emergency.copernicus.eu/activations/EMSR676/), Wildfire in Aigio, Peloponnese, Greece (Wildfire, Greece): 16 features from 4 product package(s), AOI 01 Aigio. Rows by `notation`: Burnt area (15), Active Flames (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR676. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR676] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr676-observed-event.parquet` (GeoParquet), `emsr676-observed-event.pmtiles` (tiles, layer `emsr676-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (15), `observedEventP` (1) |
| `product_type` | `GRA` (9), `DEL` (6), `FEP` (1) |
| `event_type` | `8-Wildfire` (16) |
| `obj_desc` | `Forest Fire` (16) |
| `notation` | `Burnt area` (15), `Active Flames` (1) |
| `det_method` | `Photo-interpretation` (16) |
| `dmg_src_name` | `Sentinel-2` (6), `Pleiades-1A-1B` (5), `SPOT-6-7` (4), `Sentinel-3` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR676 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR676_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR676_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1
- `EMSR676_AOI01_GRA_MONIT01_v1.zip`: AOI 01, Grading, monitoring 1, version 1
- `EMSR676_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr676/emsr676-observed-event/collection.json).
