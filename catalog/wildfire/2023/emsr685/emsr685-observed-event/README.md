# EMSR685 Fire in Tenerife, Spain: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR685](https://mapping.emergency.copernicus.eu/activations/EMSR685/), Fire in Tenerife, Spain (Wildfire, Spain): 296 features from 4 product package(s), AOI 01 Candelaria. Rows by `notation`: Burnt area (142), Active Flames (140), Fire Fronts (14). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR685. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR685] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr685-observed-event.parquet` (GeoParquet), `emsr685-observed-event.pmtiles` (tiles, layer `emsr685-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (142), `observedEventP` (140), `observedEventL` (14) |
| `product_type` | `DEL` (243), `GRA` (53) |
| `event_type` | `8-Wildfire` (296) |
| `obj_desc` | `Forest Fire` (296) |
| `notation` | `Burnt area` (142), `Active Flames` (140), `Fire Fronts` (14) |
| `det_method` | `Photo-interpretation` (296) |
| `dmg_src_name` | `GeoEye-1` (111), `WorldView-3` (100), `Sentinel-2` (85) |

## Provenance

From the EMS Rapid Mapping API record of EMSR685 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR685_AOI01_DEL_MONIT01_v2.zip`: AOI 01, Delineation, monitoring 1, version 2
- `EMSR685_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR685_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR685_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr685/emsr685-observed-event/collection.json).
