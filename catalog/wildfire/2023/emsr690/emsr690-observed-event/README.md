# EMSR690 Wildfire in North Attica, Greece: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventP`, `observedEventL`, `observedEventA`, `previousObservedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR690](https://mapping.emergency.copernicus.eu/activations/EMSR690/), Wildfire in North Attica, Greece (Wildfire, Greece; event 2023-08-22, activated 2023-08-23): 154 features from 4 product package(s), AOI 01 Parnitha Mountain. Rows by `notation`: Active Flames (89), Fire Fronts (32), Burnt area (27), and 1 more value (6 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR690. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR690] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr690-observed-event.parquet` (GeoParquet), `emsr690-observed-event.pmtiles` (tiles, layer `emsr690-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventP` (89), `observedEventL` (32), `observedEventA` (27), `previousObservedEventA` (6) |
| `product_type` | `DEL` (154) |
| `event_type` | `8-Wildfire` (154) |
| `obj_desc` | `Forest Fire` (154) |
| `notation` | `Active Flames` (89), `Fire Fronts` (32), `Burnt area` (27), `Previous burnt area` (6) |
| `det_method` | `Photo-interpretation` (154) |
| `dmg_src_name` | `GeoEye-1` (101), `Sentinel-2` (47), `WorldView-2` (6) |

## Provenance

From the EMS Rapid Mapping API record of EMSR690 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr690/emsr690-observed-event/collection.json).
