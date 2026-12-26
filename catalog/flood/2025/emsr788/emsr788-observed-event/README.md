# EMSR788 Flood in Ille-et-Vilaine, France: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `maximumFloodExtentA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR788](https://mapping.emergency.copernicus.eu/activations/EMSR788/), Flood in Ille-et-Vilaine, France (Flood, France; event 2025-01-30, activated 2025-01-29): 123,226 features from 24 product package(s), AOI 01 Ille-et-vilaine, 02 Rennes, 03 Bruz, 04 Guichen, 05 Guipry-messac, 06 Redon. Rows by `source_layer`: floodDepthA (94,611), maximumFloodExtentA (15,231), observedEventA (13,384). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR788. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR788] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr788-observed-event.parquet` (GeoParquet), `emsr788-observed-event.pmtiles` (tiles, layer `emsr788-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (94,611), `maximumFloodExtentA` (15,231), `observedEventA` (13,384) |
| `product_type` | `DEL` (123,226) |
| `event_type` | `<null>` (94,611), `5-Flood` (28,615) |
| `obj_desc` | `Estimated Flood Depth` (94,611), `Riverine flood` (28,615) |
| `notation` | `<null>` (94,611), `Maximum flood extent` (15,231), `Flooded area` (13,384) |
| `det_method` | `Semi-automatic extraction` (123,226) |
| `dmg_src_name` | `Not Applicable` (109,842), `PAZ-1` (5,283), `COSMO-SkyMed Second Generation` (2,454), `RADARSAT-2` (1,943) |
| `value` | `0.50 - 1.00` (44,447), `<null>` (28,615), `Below 0.50` (25,652), `1.00 - 2.00` (19,870) |

## Provenance

From the EMS Rapid Mapping API record of EMSR788 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr788/emsr788-observed-event/collection.json).
