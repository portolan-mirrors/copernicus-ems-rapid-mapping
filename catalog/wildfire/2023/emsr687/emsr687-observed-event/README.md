# EMSR687 Wildfire in Sterea Ellada Region, Greece: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR687](https://mapping.emergency.copernicus.eu/activations/EMSR687/), Wildfire in Sterea Ellada Region, Greece (Wildfire, Greece): 23 features from 3 product package(s), AOI 01 Prodromos-Kyriaki. Rows by `notation`: Burnt area (12), Active Flames (10), Fire Fronts (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR687. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR687] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr687-observed-event.parquet` (GeoParquet), `emsr687-observed-event.pmtiles` (tiles, layer `emsr687-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (12), `observedEventP` (10), `observedEventL` (1) |
| `product_type` | `DEL` (20), `FEP` (3) |
| `event_type` | `8-Wildfire` (23) |
| `obj_desc` | `Forest Fire` (23) |
| `notation` | `Burnt area` (12), `Active Flames` (10), `Fire Fronts` (1) |
| `det_method` | `Photo-interpretation` (23) |
| `dmg_src_name` | `Pleiades Neo` (16), `WorldView-3` (4), `Sentinel-3` (3) |

## Provenance

From the EMS Rapid Mapping API record of EMSR687 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR687_AOI01_DEL_MONIT01_v2.zip`: AOI 01, Delineation, monitoring 1, version 2
- `EMSR687_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR687_AOI01_FEP_PRODUCT_v2.zip`: AOI 01, First Estimate, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr687/emsr687-observed-event/collection.json).
