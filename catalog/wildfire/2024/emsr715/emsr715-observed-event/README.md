# EMSR715 Wildfire in Valparaiso region, Chile: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `previousObservedEventA`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR715](https://mapping.emergency.copernicus.eu/activations/EMSR715/), Wildfire in Valparaiso region, Chile (Wildfire, Chile; event 2024-02-03, activated 2024-02-04): 2,141 features from 8 product package(s), AOI 01 Valparaiso, 02 Santa Cruz, 03 Malalcahuello. Rows by `notation`: Burnt area (2,081), Previous burnt area (57), Fire Fronts (3). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR715. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR715] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr715-observed-event.parquet` (GeoParquet), `emsr715-observed-event.pmtiles` (tiles, layer `emsr715-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (2,081), `previousObservedEventA` (57), `observedEventL` (3) |
| `product_type` | `GRA` (1,092), `DEL` (1,036), `FEP` (13) |
| `event_type` | `8-Wildfire` (2,141) |
| `obj_desc` | `Forest Fire` (2,141) |
| `notation` | `Burnt area` (2,081), `Previous burnt area` (57), `Fire Fronts` (3) |
| `det_method` | `Semi-automatic extraction` (2,042), `Photo-interpretation` (99) |
| `dmg_src_name` | `WorldView-2` (2,034), `Sentinel-2` (80), `SPOT-6-7` (20), `Sentinel-3` (7) |

## Provenance

From the EMS Rapid Mapping API record of EMSR715 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr715/emsr715-observed-event/collection.json).
