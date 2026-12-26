# EMSR733 Wildfire in Attica, Greece: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR733](https://mapping.emergency.copernicus.eu/activations/EMSR733/), Wildfire in Attica, Greece (Wildfire, Greece): 15 features from 3 product package(s), AOI 01 Katsimidhi, 02 Stamata, 03 Keratea. Rows by `notation`: Burnt area (15). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR733. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR733] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr733-observed-event.parquet` (GeoParquet), `emsr733-observed-event.pmtiles` (tiles, layer `emsr733-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (15) |
| `product_type` | `GRA` (15) |
| `event_type` | `8-Wildfire` (15) |
| `obj_desc` | `Forest Fire` (15) |
| `notation` | `Burnt area` (15) |
| `det_method` | `Photo-interpretation` (15) |
| `dmg_src_name` | `WorldView-3` (15) |

## Provenance

From the EMS Rapid Mapping API record of EMSR733 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR733_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR733_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR733_AOI03_GRA_PRODUCT_v2.zip`: AOI 03, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr733/emsr733-observed-event/collection.json).
