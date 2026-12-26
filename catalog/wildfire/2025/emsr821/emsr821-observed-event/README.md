# EMSR821 Wildfire in Peloponnese, Greece: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `previousObservedEventA`, `observedEventP`) of the Copernicus EMS Rapid Mapping activation [EMSR821](https://mapping.emergency.copernicus.eu/activations/EMSR821/), Wildfire in Peloponnese, Greece (Wildfire, Greece): 94 features from 2 product package(s), AOI 01 Aetos. Rows by `notation`: Burnt area (84), Previous burnt area (9), Active Flames (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR821. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR821] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr821-observed-event.parquet` (GeoParquet), `emsr821-observed-event.pmtiles` (tiles, layer `emsr821-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (84), `previousObservedEventA` (9), `observedEventP` (1) |
| `product_type` | `DEL` (94) |
| `event_type` | `8-Wildfire` (94) |
| `obj_desc` | `Forest Fire` (94) |
| `notation` | `Burnt area` (84), `Previous burnt area` (9), `Active Flames` (1) |
| `det_method` | `Semi-automatic extraction` (93), `Photo-interpretation` (1) |
| `dmg_src_name` | `WorldView-2` (49), `GeoEye-1` (36), `Sentinel-2` (9) |

## Provenance

From the EMS Rapid Mapping API record of EMSR821 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR821_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR821_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr821/emsr821-observed-event/collection.json).
