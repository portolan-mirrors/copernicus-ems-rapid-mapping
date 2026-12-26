# EMSR726 Forest Fires in Toledo District, Belize: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `previousObservedEventA`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR726](https://mapping.emergency.copernicus.eu/activations/EMSR726/), Forest Fires in Toledo District, Belize (Wildfire, Belize; event 2024-05-23, activated 2024-05-23): 1,305 features from 10 product package(s), AOI 01 Douglas da Silva, 02 San Pedro Columbia, 03 Monkey River Town, 04 Otoxha. Rows by `notation`: Burnt area (1,215), Active Flames (53), Previous burnt area (28), and 1 more value (9 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR726. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR726] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr726-observed-event.parquet` (GeoParquet), `emsr726-observed-event.pmtiles` (tiles, layer `emsr726-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (1,215), `observedEventP` (53), `previousObservedEventA` (28), `observedEventL` (9) |
| `product_type` | `GRA` (686), `DEL` (619) |
| `event_type` | `8-Wildfire` (1,305) |
| `obj_desc` | `Forest Fire` (1,305) |
| `notation` | `Burnt area` (1,215), `Active Flames` (53), `Previous burnt area` (28), `Fire Fronts` (9) |
| `det_method` | `Photo-interpretation` (1,074), `Semi-automatic extraction` (231) |
| `dmg_src_name` | `WorldView-3` (535), `SPOT-6-7` (488), `Sentinel-2` (170), `WorldView-2` (112) |

## Provenance

From the EMS Rapid Mapping API record of EMSR726 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr726/emsr726-observed-event/collection.json).
