# EMSR756 Flood in South West Poland: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`, `maximumFloodExtentA`) of the Copernicus EMS Rapid Mapping activation [EMSR756](https://mapping.emergency.copernicus.eu/activations/EMSR756/), Flood in South West Poland (Flood, Poland, Czechia; event 2024-09-14, activated 2024-09-13): 53,252 features from 34 product package(s), AOI 01 Swidnica, 02 Jelenia Gora, 03 Nysa, 04 Raciborz, 05 Ostrava, 06 Wroclaw, 07 Scinawa, 08 Glogow, 09 Boleslawiec, 10 Nowogrod Bobrzanski, 11 Krosno Odrzanskie, 13 Klodzko, 14 Bystrzyca Klodzca, 15 Paczkow, 16 Nysa city, 17 Kamieniec Zabkowicki, 18 Ladek Zdroj, 19 Stronie Slaskie, 20 Glucholazy. Rows by `source_layer`: floodDepthA (35,952), observedEventA (9,234), maximumFloodExtentA (8,066). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR756. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR756] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr756-observed-event.parquet` (GeoParquet), `emsr756-observed-event.pmtiles` (tiles, layer `emsr756-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (35,952), `observedEventA` (9,234), `maximumFloodExtentA` (8,066) |
| `product_type` | `DEL` (52,398), `GRA` (854) |
| `event_type` | `<null>` (35,952), `5-Flood` (17,290), `6-Mass Movement` (10) |
| `obj_desc` | `Estimated Flood Depth` (35,952), `Riverine flood` (16,772), `Flash flood` (487), `Coastal flood` (31) |
| `notation` | `<null>` (35,952), `Maximum flood extent` (8,066), `Flooded area` (7,956), `Flood trace` (1,268) |
| `det_method` | `Semi-automatic extraction` (49,472), `2` (2,229), `Photo-interpretation` (1,551) |
| `dmg_src_name` | `Not Applicable` (44,018), `Sentinel-2` (3,027), `PAZ-1` (2,049), `COSMO-SkyMed Second Generation` (1,650) |
| `value` | `<null>` (17,300), `Below 0.50` (12,185), `2.00 - 4.00` (7,694), `0.50 - 1.00` (6,926) |

## Provenance

From the EMS Rapid Mapping API record of EMSR756 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr756/emsr756-observed-event/collection.json).
