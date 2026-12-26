# EMSR837 Wildfires in West Spain: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`, `previousObservedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR837](https://mapping.emergency.copernicus.eu/activations/EMSR837/), Wildfires in West Spain (Wildfire, Spain; event 2025-08-15, activated 2025-08-15): 70,740 features from 68 product package(s), AOI 01 Ourense Province, 02 Odollo, 03 Portilla de la Reina, 04 Villablino, 05 Jimenez de Jamuz, 06 Ferreruela, 07 Plasencia, 08 Llerena, 09 Paradina, 10 San Bartolome de Pinares, 11 El Herradon, 12 A Gudina, 13 Verin, 14 Monforte De Lemos, 15 Garano, 16 Canalejas, 17 San Cristobal de los Mochuelos. Rows by `notation`: Burnt area (68,526), Active Flames (1,651), Fire Fronts (538), and 1 more value (25 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR837. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR837] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr837-observed-event.parquet` (GeoParquet), `emsr837-observed-event.pmtiles` (tiles, layer `emsr837-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (68,526), `observedEventP` (1,651), `observedEventL` (538), `previousObservedEventA` (25) |
| `product_type` | `DEL` (51,061), `GRA` (19,394), `FEP` (285) |
| `event_type` | `8-Wildfire` (70,740) |
| `obj_desc` | `Forest Fire` (69,164), `Land fire: Brush, bush, Pasture` (1,576) |
| `notation` | `Burnt area` (68,526), `Active Flames` (1,651), `Fire Fronts` (538), `Previous burnt area` (25) |
| `det_method` | `Semi-automatic extraction` (66,410), `Automatic extraction` (2,222), `Photo-interpretation` (2,108) |
| `dmg_src_name` | `WorldView-2` (20,730), `SPOT-6-7` (17,140), `Sentinel-2` (13,605), `Legion` (8,986) |

## Provenance

From the EMS Rapid Mapping API record of EMSR837 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr837/emsr837-observed-event/collection.json).
