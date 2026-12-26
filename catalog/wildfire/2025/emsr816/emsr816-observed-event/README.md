# EMSR816 Wildfire in Albania: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `previousObservedEventA`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR816](https://mapping.emergency.copernicus.eu/activations/EMSR816/), Wildfire in Albania (Wildfire, Albania): 2,190 features from 11 product package(s), AOI 01 Gure Lure, 02 Dukat. Rows by `notation`: Burnt area (2,089), Active Flames (80), Previous burnt area (12), and 1 more values (9 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR816. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR816] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr816-observed-event.parquet` (GeoParquet), `emsr816-observed-event.pmtiles` (tiles, layer `emsr816-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (2,089), `observedEventP` (80), `previousObservedEventA` (12), `observedEventL` (9) |
| `product_type` | `DEL` (1,411), `GRA` (683), `FEP` (96) |
| `event_type` | `8-Wildfire` (2,190) |
| `obj_desc` | `Forest Fire` (2,190) |
| `notation` | `Burnt area` (2,089), `Active Flames` (80), `Previous burnt area` (12), `Fire Fronts` (9) |
| `det_method` | `Semi-automatic extraction` (2,084), `Photo-interpretation` (106) |
| `dmg_src_name` | `SPOT-6-7` (937), `WorldView-3` (632), `Pleiades-1A-1B` (338), `Sentinel-2` (204) |

## Provenance

From the EMS Rapid Mapping API record of EMSR816 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR816_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR816_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR816_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR816_AOI01_DEL_MONIT04_v2.zip`: AOI 01, Delineation, monitoring 4, version 2
- `EMSR816_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR816_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1
- `EMSR816_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR816_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR816_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR816_AOI02_FEP_PRODUCT_v1.zip`: AOI 02, First Estimate, first product, version 1
- `EMSR816_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr816/emsr816-observed-event/collection.json).
