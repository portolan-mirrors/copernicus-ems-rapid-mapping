# EMSR920 Wildfire in Huertgen Forest, Germany and Belgium: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR920](https://mapping.emergency.copernicus.eu/activations/EMSR920/), Wildfire in Huertgen Forest, Germany and Belgium (Wildfire, Germany, Belgium): 149 features from 11 product package(s), AOI 01 Huertgen Forest, 02 Langenfeld, 03 Hautes - Fagnes. Rows by `notation`: Burnt area (115), Active Flames (28), Fire Fronts (6). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR920. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR920] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr920-observed-event.parquet` (GeoParquet), `emsr920-observed-event.pmtiles` (tiles, layer `emsr920-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (115), `observedEventP` (28), `observedEventL` (6) |
| `product_type` | `DEL` (81), `GRA` (68) |
| `event_type` | `8-Wildfire` (149) |
| `obj_desc` | `Forest Fire` (149) |
| `notation` | `Burnt area` (115), `Active Flames` (28), `Fire Fronts` (6) |
| `det_method` | `Semi-automatic extraction` (108), `Photo-interpretation` (41) |
| `dmg_src_name` | `WorldView-3` (64), `Sentinel-2` (52), `SPOT-6-7` (21), `GeoSat-2` (7) |

## Provenance

From the EMS Rapid Mapping API record of EMSR920 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR920_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR920_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR920_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR920_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR920_AOI03_DEL_MONIT01_v1.zip`: AOI 03, Delineation, monitoring 1, version 1
- `EMSR920_AOI03_DEL_MONIT02_v1.zip`: AOI 03, Delineation, monitoring 2, version 1
- `EMSR920_AOI03_DEL_MONIT03_v1.zip`: AOI 03, Delineation, monitoring 3, version 1
- `EMSR920_AOI03_DEL_MONIT04_v1.zip`: AOI 03, Delineation, monitoring 4, version 1
- `EMSR920_AOI03_DEL_MONIT05_v1.zip`: AOI 03, Delineation, monitoring 5, version 1
- `EMSR920_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1
- `EMSR920_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr920/emsr920-observed-event/collection.json).
