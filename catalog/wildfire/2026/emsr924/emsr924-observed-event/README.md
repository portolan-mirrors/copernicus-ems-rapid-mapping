# EMSR924 Wildfire in Friuli, Italy: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`) of the Copernicus EMS Rapid Mapping activation [EMSR924](https://mapping.emergency.copernicus.eu/activations/EMSR924/), Wildfire in Friuli, Italy (Wildfire, Italy; event 2026-08-13, activated 2026-08-16): 283 features from 4 product package(s), AOI 01 Tolmezzo. Rows by `notation`: Burnt area (278), Active Flames (5). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR924. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR924] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr924-observed-event.parquet` (GeoParquet), `emsr924-observed-event.pmtiles` (tiles, layer `emsr924-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (278), `observedEventP` (5) |
| `product_type` | `GRA` (186), `DEL` (79), `FEP` (18) |
| `event_type` | `8-Wildfire` (283) |
| `obj_desc` | `Forest Fire` (283) |
| `notation` | `Burnt area` (278), `Active Flames` (5) |
| `det_method` | `Semi-automatic extraction` (278), `Photo-interpretation` (5) |
| `dmg_src_name` | `Legion` (265), `Sentinel-2` (18) |

## Provenance

From the EMS Rapid Mapping API record of EMSR924 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr924/emsr924-observed-event/collection.json).
