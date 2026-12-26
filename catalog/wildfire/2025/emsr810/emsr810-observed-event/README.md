# EMSR810 Wildfire in Saxony, Germany: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`) of the Copernicus EMS Rapid Mapping activation [EMSR810](https://mapping.emergency.copernicus.eu/activations/EMSR810/), Wildfire in Saxony, Germany (Wildfire, Germany; event 2025-07-02, activated 2025-07-03): 316 features from 4 product package(s), AOI 01 Zeithain. Rows by `notation`: Burnt area (307), Active Flames (9). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR810. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR810] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr810-observed-event.parquet` (GeoParquet), `emsr810-observed-event.pmtiles` (tiles, layer `emsr810-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (307), `observedEventP` (9) |
| `product_type` | `DEL` (277), `GRA` (39) |
| `event_type` | `8-Wildfire` (316) |
| `obj_desc` | `Land fire: Brush, bush, Pasture` (316) |
| `notation` | `Burnt area` (307), `Active Flames` (9) |
| `det_method` | `Semi-automatic extraction` (307), `Photo-interpretation` (9) |
| `dmg_src_name` | `Pleiades Neo` (150), `Pleiades-1A-1B` (89), `Legion` (77) |

## Provenance

From the EMS Rapid Mapping API record of EMSR810 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr810/emsr810-observed-event/collection.json).
