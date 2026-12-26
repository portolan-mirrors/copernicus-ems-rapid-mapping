# EMSR831 Wildfire in Beiras e Serra da Estrela, Portugal: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR831](https://mapping.emergency.copernicus.eu/activations/EMSR831/), Wildfire in Beiras e Serra da Estrela, Portugal (Wildfire, Portugal; event 2025-08-09, activated 2025-08-11): 15,397 features from 20 product package(s), AOI 01 Trancoso, 02 Barroca Grande. Rows by `notation`: Burnt area (14,344), Active Flames (761), Fire Fronts (292). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR831. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR831] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr831-observed-event.parquet` (GeoParquet), `emsr831-observed-event.pmtiles` (tiles, layer `emsr831-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (14,344), `observedEventP` (761), `observedEventL` (292) |
| `product_type` | `DEL` (15,273), `FEP` (124) |
| `event_type` | `8-Wildfire` (15,397) |
| `obj_desc` | `Forest Fire` (15,397) |
| `notation` | `Burnt area` (14,344), `Active Flames` (761), `Fire Fronts` (292) |
| `det_method` | `Semi-automatic extraction` (13,478), `Photo-interpretation` (1,919) |
| `dmg_src_name` | `SPOT-6-7` (8,851), `Sentinel-2` (3,295), `WorldView-2` (1,014), `Legion` (852) |

## Provenance

From the EMS Rapid Mapping API record of EMSR831 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr831/emsr831-observed-event/collection.json).
