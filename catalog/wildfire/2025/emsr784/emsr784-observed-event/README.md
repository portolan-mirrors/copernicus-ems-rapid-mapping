# EMSR784 Wildfire in New Caledonia, France: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `previousObservedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR784](https://mapping.emergency.copernicus.eu/activations/EMSR784/), Wildfire in New Caledonia, France (Wildfire, France): 134 features from 3 product package(s), AOI 01 Prony. Rows by `notation`: Burnt area (122), Previous burnt area (12). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR784. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR784] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr784-observed-event.parquet` (GeoParquet), `emsr784-observed-event.pmtiles` (tiles, layer `emsr784-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (122), `previousObservedEventA` (12) |
| `product_type` | `DEL` (134) |
| `event_type` | `8-Wildfire` (134) |
| `obj_desc` | `Forest Fire` (134) |
| `notation` | `Burnt area` (122), `Previous burnt area` (12) |
| `det_method` | `Semi-automatic extraction` (134) |
| `dmg_src_name` | `SPOT-6-7` (69), `PlanetScope` (38), `Pleiades-1A-1B` (27) |

## Provenance

From the EMS Rapid Mapping API record of EMSR784 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR784_AOI01_DEL_MONIT01_v2.zip`: AOI 01, Delineation, monitoring 1, version 2
- `EMSR784_AOI01_DEL_MONIT02_v2.zip`: AOI 01, Delineation, monitoring 2, version 2
- `EMSR784_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr784/emsr784-observed-event/collection.json).
