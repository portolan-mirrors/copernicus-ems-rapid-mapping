# EMSR940 Flood in Maldives: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `floodDepthA`, `modelledEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR940](https://mapping.emergency.copernicus.eu/activations/EMSR940/), Flood in Maldives (Flood, Maldives; event 2026-12-10, activated 2026-12-12): 40 features from 1 product package(s), AOI 02 Fonadhoo. Rows by `notation`: null on 4; Flood trace (26), Flooded area (10). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR940. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR940] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr940-observed-event.parquet` (GeoParquet), `emsr940-observed-event.pmtiles` (tiles, layer `emsr940-observed-event`), `styles/default.json`.

## Columns

24 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (32), `floodDepthA` (4), `modelledEventA` (4) |
| `product_type` | `DEL` (40) |
| `event_type` | `5-Flood` (36), `<null>` (4) |
| `obj_desc` | `Coastal flood` (36), `Estimated Flood Depth` (4) |
| `notation` | `Flood trace` (26), `Flooded area` (10), `<null>` (4) |
| `det_method` | `Semi-automatic extraction` (36), `Modelling` (4) |
| `dmg_src_name` | `Sentinel-2` (32), `Not Applicable` (8) |
| `value` | `<null>` (36), `Below 0.50` (4) |

## Provenance

From the EMS Rapid Mapping API record of EMSR940 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr940/emsr940-observed-event/collection.json).
