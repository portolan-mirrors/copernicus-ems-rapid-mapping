# EMSR675 Wildfire on Rhodes island, Greece: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventP`, `observedEventL`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR675](https://mapping.emergency.copernicus.eu/activations/EMSR675/), Wildfire on Rhodes island, Greece (Wildfire, Greece; event 2023-07-18, activated 2023-07-19): 307 features from 11 product package(s), AOI 01 Salakos. Rows by `notation`: Active Flames (218), Fire Fronts (46), Burnt area (43). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR675. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR675] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr675-observed-event.parquet` (GeoParquet), `emsr675-observed-event.pmtiles` (tiles, layer `emsr675-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventP` (218), `observedEventL` (46), `observedEventA` (43) |
| `product_type` | `DEL` (291), `GRA` (15), `FEP` (1) |
| `event_type` | `8-Wildfire` (307) |
| `obj_desc` | `Forest Fire` (307) |
| `notation` | `Active Flames` (218), `Fire Fronts` (46), `Burnt area` (43) |
| `det_method` | `Photo-interpretation` (307) |
| `dmg_src_name` | `GeoEye-1` (120), `WorldView-2` (79), `WorldView-3` (57), `Pleiades-1A-1B` (27) |

## Provenance

From the EMS Rapid Mapping API record of EMSR675 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr675/emsr675-observed-event/collection.json).
