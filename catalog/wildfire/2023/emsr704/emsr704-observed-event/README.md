# EMSR704 Wildfire in Valencia region, Spain: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR704](https://mapping.emergency.copernicus.eu/activations/EMSR704/), Wildfire in Valencia region, Spain (Wildfire, Spain): 58 features from 2 product package(s), AOI 01 Villalonga. Rows by `notation`: Burnt area (41), Active Flames (13), Fire Fronts (4). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR704. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR704] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr704-observed-event.parquet` (GeoParquet), `emsr704-observed-event.pmtiles` (tiles, layer `emsr704-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (41), `observedEventP` (13), `observedEventL` (4) |
| `product_type` | `DEL` (37), `GRA` (21) |
| `event_type` | `8-Wildfire` (58) |
| `obj_desc` | `Forest Fire` (58) |
| `notation` | `Burnt area` (41), `Active Flames` (13), `Fire Fronts` (4) |
| `det_method` | `Photo-interpretation` (58) |
| `dmg_src_name` | `SPOT-6-7` (37), `SkySat` (11), `PlanetScope` (10) |

## Provenance

From the EMS Rapid Mapping API record of EMSR704 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR704_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR704_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr704/emsr704-observed-event/collection.json).
