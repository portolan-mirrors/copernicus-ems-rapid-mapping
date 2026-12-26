# EMSR836 Wildfires in Montenegro: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR836](https://mapping.emergency.copernicus.eu/activations/EMSR836/), Wildfires in Montenegro (Wildfire, Montenegro): 2,239 features from 19 product package(s), AOI 01 Podgorica Region, 02 Korita, 03 Dresaj, 04 Danilovgrad North, 05 Rastovac, 06 Canj Kufin. Rows by `notation`: Burnt area (2,111), Active Flames (104), Fire Fronts (24). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR836. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR836] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr836-observed-event.parquet` (GeoParquet), `emsr836-observed-event.pmtiles` (tiles, layer `emsr836-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (2,111), `observedEventP` (104), `observedEventL` (24) |
| `product_type` | `DEL` (1,344), `GRA` (671), `FEP` (224) |
| `event_type` | `8-Wildfire` (2,239) |
| `obj_desc` | `Forest Fire` (2,239) |
| `notation` | `Burnt area` (2,111), `Active Flames` (104), `Fire Fronts` (24) |
| `det_method` | `Semi-automatic extraction` (2,111), `Photo-interpretation` (128) |
| `dmg_src_name` | `Legion` (908), `SPOT-6-7` (740), `Sentinel-2` (224), `GeoEye-1` (212) |

## Provenance

From the EMS Rapid Mapping API record of EMSR836 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR836_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR836_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR836_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1
- `EMSR836_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2
- `EMSR836_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR836_AOI02_DEL_PRODUCT_v2.zip`: AOI 02, Delineation, first product, version 2
- `EMSR836_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR836_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1
- `EMSR836_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR836_AOI04_DEL_MONIT01_v1.zip`: AOI 04, Delineation, monitoring 1, version 1
- `EMSR836_AOI04_DEL_PRODUCT_v2.zip`: AOI 04, Delineation, first product, version 2
- `EMSR836_AOI04_FEP_PRODUCT_v1.zip`: AOI 04, First Estimate, first product, version 1
- `EMSR836_AOI04_GRA_PRODUCT_v2.zip`: AOI 04, Grading, first product, version 2
- `EMSR836_AOI05_DEL_MONIT01_v1.zip`: AOI 05, Delineation, monitoring 1, version 1
- `EMSR836_AOI05_DEL_PRODUCT_v1.zip`: AOI 05, Delineation, first product, version 1
- `EMSR836_AOI05_FEP_PRODUCT_v1.zip`: AOI 05, First Estimate, first product, version 1
- `EMSR836_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR836_AOI06_FEP_PRODUCT_v1.zip`: AOI 06, First Estimate, first product, version 1
- `EMSR836_AOI06_GRA_PRODUCT_v2.zip`: AOI 06, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr836/emsr836-observed-event/collection.json).
