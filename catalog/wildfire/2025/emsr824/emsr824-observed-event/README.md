# EMSR824 Wildfire in Portugal: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`, `previousObservedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR824](https://mapping.emergency.copernicus.eu/activations/EMSR824/), Wildfire in Portugal (Wildfire, Portugal): 3,531 features from 14 product package(s), AOI 01 Arouca, 02 Ponte da Barca, 03 Vila Real. Rows by `notation`: Burnt area (3,329), Active Flames (82), Fire Fronts (68), and 1 more values (52 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR824. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR824] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr824-observed-event.parquet` (GeoParquet), `emsr824-observed-event.pmtiles` (tiles, layer `emsr824-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (3,329), `observedEventP` (82), `observedEventL` (68), `previousObservedEventA` (52) |
| `product_type` | `DEL` (3,516), `FEP` (15) |
| `event_type` | `8-Wildfire` (3,531) |
| `obj_desc` | `Forest Fire` (3,531) |
| `notation` | `Burnt area` (3,329), `Active Flames` (82), `Fire Fronts` (68), `Previous burnt area` (52) |
| `det_method` | `Semi-automatic extraction` (2,667), `Photo-interpretation` (864) |
| `dmg_src_name` | `SPOT-6-7` (1,674), `Pleiades-1A-1B` (733), `WorldView-2` (705), `Legion` (222) |

## Provenance

From the EMS Rapid Mapping API record of EMSR824 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR824_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR824_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR824_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR824_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR824_AOI02_DEL_MONIT02_v1.zip`: AOI 02, Delineation, monitoring 2, version 1
- `EMSR824_AOI02_DEL_MONIT03_v1.zip`: AOI 02, Delineation, monitoring 3, version 1
- `EMSR824_AOI02_DEL_MONIT04_v1.zip`: AOI 02, Delineation, monitoring 4, version 1
- `EMSR824_AOI02_DEL_MONIT05_v1.zip`: AOI 02, Delineation, monitoring 5, version 1
- `EMSR824_AOI02_DEL_MONIT06_v1.zip`: AOI 02, Delineation, monitoring 6, version 1
- `EMSR824_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR824_AOI02_FEP_PRODUCT_v1.zip`: AOI 02, First Estimate, first product, version 1
- `EMSR824_AOI03_DEL_MONIT01_v1.zip`: AOI 03, Delineation, monitoring 1, version 1
- `EMSR824_AOI03_DEL_MONIT02_v1.zip`: AOI 03, Delineation, monitoring 2, version 1
- `EMSR824_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr824/emsr824-observed-event/collection.json).
