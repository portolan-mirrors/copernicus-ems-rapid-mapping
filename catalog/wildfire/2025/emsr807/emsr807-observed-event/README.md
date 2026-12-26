# EMSR807 Wildfire in Greece: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR807](https://mapping.emergency.copernicus.eu/activations/EMSR807/), Wildfire in Greece (Wildfire, Greece): 5 features from 2 product package(s), AOI 01 Thymari. Rows by `notation`: Burnt area (5). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR807. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR807] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr807-observed-event.parquet` (GeoParquet), `emsr807-observed-event.pmtiles` (tiles, layer `emsr807-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (5) |
| `product_type` | `GRA` (5) |
| `event_type` | `8-Wildfire` (5) |
| `obj_desc` | `Land fire: Brush, bush, Pasture` (5) |
| `notation` | `Burnt area` (5) |
| `det_method` | `Semi-automatic extraction` (5) |
| `dmg_src_name` | `SPOT-6-7` (3), `GeoEye-1` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR807 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR807_AOI01_GRA_MONIT01_v2.zip`: AOI 01, Grading, monitoring 1, version 2
- `EMSR807_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr807/emsr807-observed-event/collection.json).
