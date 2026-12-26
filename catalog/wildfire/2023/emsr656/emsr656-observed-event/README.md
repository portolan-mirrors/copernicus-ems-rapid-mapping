# EMSR656 Fire in Castellon and Teruel provinces, Spain: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventP`, `observedEventA`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR656](https://mapping.emergency.copernicus.eu/activations/EMSR656/), Fire in Castellon and Teruel provinces, Spain (Wildfire, Spain): 59 features from 5 product package(s), AOI 01 Villanueva de Viver. Rows by `notation`: Active Flames (47), Burnt area (7), Fire Fronts (5). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR656. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR656] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr656-observed-event.parquet` (GeoParquet), `emsr656-observed-event.pmtiles` (tiles, layer `emsr656-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventP` (47), `observedEventA` (7), `observedEventL` (5) |
| `product_type` | `DEL` (54), `FEP` (4), `GRA` (1) |
| `event_type` | `8-Wildfire` (59) |
| `obj_desc` | `Forest Fire` (59) |
| `notation` | `Active Flames` (47), `Burnt area` (7), `Fire Fronts` (5) |
| `det_method` | `Photo-interpretation` (59) |
| `dmg_src_name` | `GeoEye-1` (32), `SPOT-6-7` (23), `Sentinel-3` (4) |

## Provenance

From the EMS Rapid Mapping API record of EMSR656 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR656_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR656_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR656_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR656_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1
- `EMSR656_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr656/emsr656-observed-event/collection.json).
