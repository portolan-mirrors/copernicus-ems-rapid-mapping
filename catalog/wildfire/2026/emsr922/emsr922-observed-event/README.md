# EMSR922 Wildfire in Montenegro and Bosnia and Herzegovina: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`, `previousObservedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR922](https://mapping.emergency.copernicus.eu/activations/EMSR922/), Wildfire in Montenegro and Bosnia and Herzegovina (Wildfire, Bosnia and Herzegovina, Montenegro; event 2026-08-14, activated 2026-08-15): 51,134 features from 64 product package(s), AOI 01 Strasevina, 02 Gjerana, 03 Maganik i Velje duboko, 04 Klopot Momce i Krzanja, 05 Krstac. Rows by `notation`: Burnt area (50,123), Active Flames (905), Fire Fronts (82), and 1 more value (24 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR922. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR922] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr922-observed-event.parquet` (GeoParquet), `emsr922-observed-event.pmtiles` (tiles, layer `emsr922-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (50,123), `observedEventP` (905), `observedEventL` (82), `previousObservedEventA` (24) |
| `product_type` | `DEL` (49,786), `GRA` (1,034), `FEP` (314) |
| `event_type` | `8-Wildfire` (51,134) |
| `obj_desc` | `Forest Fire` (47,630), `Land fire: Brush, bush, Pasture` (3,504) |
| `notation` | `Burnt area` (50,123), `Active Flames` (905), `Fire Fronts` (82), `Previous burnt area` (24) |
| `det_method` | `Semi-automatic extraction` (49,886), `Photo-interpretation` (1,248) |
| `dmg_src_name` | `Legion` (35,446), `WorldView-3` (7,795), `Sentinel-2` (4,208), `SPOT-6-7` (1,622) |

## Provenance

From the EMS Rapid Mapping API record of EMSR922 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr922/emsr922-observed-event/collection.json).
