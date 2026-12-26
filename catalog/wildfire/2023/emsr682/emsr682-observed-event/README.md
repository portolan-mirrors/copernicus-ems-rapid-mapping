# EMSR682 Wildfire in Portbou, Spain: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR682](https://mapping.emergency.copernicus.eu/activations/EMSR682/), Wildfire in Portbou, Spain (Wildfire, Spain): 10 features from 2 product package(s), AOI 01 Portbou. Rows by `notation`: Burnt area (10). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR682. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR682] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr682-observed-event.parquet` (GeoParquet), `emsr682-observed-event.pmtiles` (tiles, layer `emsr682-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (10) |
| `product_type` | `GRA` (9), `FEP` (1) |
| `event_type` | `8-Wildfire` (10) |
| `obj_desc` | `Forest Fire` (10) |
| `notation` | `Burnt area` (10) |
| `det_method` | `Photo-interpretation` (10) |
| `dmg_src_name` | `Pleiades-1A-1B` (9), `Sentinel-3` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR682 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR682_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1
- `EMSR682_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr682/emsr682-observed-event/collection.json).
