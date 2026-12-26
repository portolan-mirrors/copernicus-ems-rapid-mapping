# EMSR694 Flood in Spain: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR694](https://mapping.emergency.copernicus.eu/activations/EMSR694/), Flood in Spain (Flood, Spain): 270 features from 2 product package(s), AOI 02 Calalberche, 03 El Alamo. Rows by `notation`: Flood trace (224), Flooded area (46). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR694. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR694] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr694-observed-event.parquet` (GeoParquet), `emsr694-observed-event.pmtiles` (tiles, layer `emsr694-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (270) |
| `product_type` | `GRA` (270) |
| `event_type` | `5-Flood` (270) |
| `obj_desc` | `Flash flood` (172), `Riverine flood` (98) |
| `notation` | `Flood trace` (224), `Flooded area` (46) |
| `det_method` | `Photo-interpretation` (270) |
| `dmg_src_name` | `Pleiades-1A-1B` (270) |

## Provenance

From the EMS Rapid Mapping API record of EMSR694 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR694_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR694_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr694/emsr694-observed-event/collection.json).
