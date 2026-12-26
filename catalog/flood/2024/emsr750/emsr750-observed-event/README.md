# EMSR750 Flood in Sudan: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR750](https://mapping.emergency.copernicus.eu/activations/EMSR750/), Flood in Sudan (Flood, Sudan): 154 features from 5 product package(s), AOI 01 Arbaat Dam, 02 Khor Maluqirm, 03 Eshnik District, 05 Port Sudan. Rows by `notation`: Flooded area (84), Flood trace (68), Withdrawn water (1), and 1 more values (1 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR750. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR750] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr750-observed-event.parquet` (GeoParquet), `emsr750-observed-event.pmtiles` (tiles, layer `emsr750-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (153), `observedEventL` (1) |
| `product_type` | `GRA` (154) |
| `event_type` | `5-Flood` (152), `7-Withdrawn water` (1), `998-Other` (1) |
| `obj_desc` | `Flash flood` (152), `Withdrawn water` (1), `Other` (1) |
| `notation` | `Flooded area` (84), `Flood trace` (68), `Withdrawn water` (1), `Traffic jam` (1) |
| `det_method` | `Photo-interpretation` (140), `Semi-automatic extraction` (14) |
| `dmg_src_name` | `Pleiades-1A-1B` (154) |

## Provenance

From the EMS Rapid Mapping API record of EMSR750 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR750_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR750_AOI02_GRA_MONIT01_v1.zip`: AOI 02, Grading, monitoring 1, version 1
- `EMSR750_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR750_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR750_AOI05_GRA_PRODUCT_v2.zip`: AOI 05, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr750/emsr750-observed-event/collection.json).
