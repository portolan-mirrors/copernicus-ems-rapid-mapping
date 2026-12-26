# EMSR898 Wildfire in La Mierla, Spain: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR898](https://mapping.emergency.copernicus.eu/activations/EMSR898/), Wildfire in La Mierla, Spain (Wildfire, Spain): 22,442 features from 8 product package(s), AOI 01 La Mierla, 02 Selas. Rows by `notation`: Burnt area (22,176), Active Flames (233), Fire Fronts (33). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR898. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR898] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr898-observed-event.parquet` (GeoParquet), `emsr898-observed-event.pmtiles` (tiles, layer `emsr898-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (22,176), `observedEventP` (233), `observedEventL` (33) |
| `product_type` | `GRA` (17,341), `DEL` (5,101) |
| `event_type` | `8-Wildfire` (22,442) |
| `obj_desc` | `Forest Fire` (22,442) |
| `notation` | `Burnt area` (22,176), `Active Flames` (233), `Fire Fronts` (33) |
| `det_method` | `Semi-automatic extraction` (22,167), `Photo-interpretation` (275) |
| `dmg_src_name` | `Legion` (19,764), `Sentinel-2` (1,405), `PlanetScope` (1,155), `Pleiades-1A-1B` (118) |

## Provenance

From the EMS Rapid Mapping API record of EMSR898 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR898_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR898_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR898_AOI01_DEL_MONIT03_v2.zip`: AOI 01, Delineation, monitoring 3, version 2
- `EMSR898_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR898_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR898_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR898_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR898_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr898/emsr898-observed-event/collection.json).
