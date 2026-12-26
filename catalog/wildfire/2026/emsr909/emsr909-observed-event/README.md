# EMSR909 Wildfires in Viotia, Greece: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`, `previousObservedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR909](https://mapping.emergency.copernicus.eu/activations/EMSR909/), Wildfires in Viotia, Greece (Wildfire, Greece; event 2026-07-31, activated 2026-07-31): 3,026 features from 7 product package(s), AOI 01 Vilia. Rows by `notation`: Burnt area (2,912), Active Flames (80), Fire Fronts (28), and 1 more value (6 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR909. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR909] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr909-observed-event.parquet` (GeoParquet), `emsr909-observed-event.pmtiles` (tiles, layer `emsr909-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (2,912), `observedEventP` (80), `observedEventL` (28), `previousObservedEventA` (6) |
| `product_type` | `DEL` (2,423), `GRA` (583), `FEP` (20) |
| `event_type` | `8-Wildfire` (3,026) |
| `obj_desc` | `Land fire: Brush, bush, Pasture` (3,026) |
| `notation` | `Burnt area` (2,912), `Active Flames` (80), `Fire Fronts` (28), `Previous burnt area` (6) |
| `det_method` | `Semi-automatic extraction` (2,900), `Photo-interpretation` (126) |
| `dmg_src_name` | `Legion` (1,343), `Sentinel-2` (866), `SPOT-6-7` (817) |

## Provenance

From the EMS Rapid Mapping API record of EMSR909 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr909/emsr909-observed-event/collection.json).
