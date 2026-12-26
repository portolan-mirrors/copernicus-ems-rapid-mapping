# EMSR914 Wildfire in Serbia: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR914](https://mapping.emergency.copernicus.eu/activations/EMSR914/), Wildfire in Serbia (Wildfire, Serbia; event 2026-08-02, activated 2026-08-08): 23,840 features from 40 product package(s), AOI 01 Kraljevo-Maglic-Stolovi Mountain, 02 Kovin-Deliblato Sands, 03 Zajecar-Gabrovnica, 04 Lukovo. Rows by `notation`: Burnt area (23,154), Active Flames (646), Fire Fronts (40). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR914. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR914] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr914-observed-event.parquet` (GeoParquet), `emsr914-observed-event.pmtiles` (tiles, layer `emsr914-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (23,154), `observedEventP` (646), `observedEventL` (40) |
| `product_type` | `DEL` (22,976), `GRA` (549), `FEP` (315) |
| `event_type` | `8-Wildfire` (23,840) |
| `obj_desc` | `Forest Fire` (23,840) |
| `notation` | `Burnt area` (23,154), `Active Flames` (646), `Fire Fronts` (40) |
| `det_method` | `Semi-automatic extraction` (15,914), `Photo-interpretation` (7,925), `Automatic extraction` (1) |
| `dmg_src_name` | `Legion` (20,712), `SPOT-6-7` (2,162), `Sentinel-2` (849), `GeoSat-2` (117) |

## Provenance

From the EMS Rapid Mapping API record of EMSR914 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file). Not mirrored (the backend answered an error): `EMSR914_AOI01_GRA_PRODUCT_v2.zip`.

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr914/emsr914-observed-event/collection.json).
