# EMSR811 Wildfire in Latakia, Syria: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `previousObservedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR811](https://mapping.emergency.copernicus.eu/activations/EMSR811/), Wildfire in Latakia, Syria (Wildfire, Syria): 11,967 features from 9 product package(s), AOI 01 Turkmen Mountain. Rows by `notation`: Burnt area (11,839), Previous burnt area (76), Active Flames (51), and 1 more values (1 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR811. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR811] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr811-observed-event.parquet` (GeoParquet), `emsr811-observed-event.pmtiles` (tiles, layer `emsr811-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (11,839), `previousObservedEventA` (76), `observedEventP` (51), `observedEventL` (1) |
| `product_type` | `DEL` (10,076), `GRA` (1,891) |
| `event_type` | `8-Wildfire` (11,967) |
| `obj_desc` | `Forest Fire` (11,967) |
| `notation` | `Burnt area` (11,839), `Previous burnt area` (76), `Active Flames` (51), `Fire Fronts` (1) |
| `det_method` | `Semi-automatic extraction` (11,915), `Photo-interpretation` (52) |
| `dmg_src_name` | `GeoEye-1` (5,130), `Pleiades-1A-1B` (3,133), `SPOT-6-7` (2,590), `WorldView-3` (1,038) |

## Provenance

From the EMS Rapid Mapping API record of EMSR811 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR811_AOI01_DEL_MONIT01_v2.zip`: AOI 01, Delineation, monitoring 1, version 2
- `EMSR811_AOI01_DEL_MONIT02_v2.zip`: AOI 01, Delineation, monitoring 2, version 2
- `EMSR811_AOI01_DEL_MONIT03_v2.zip`: AOI 01, Delineation, monitoring 3, version 2
- `EMSR811_AOI01_DEL_MONIT04_v2.zip`: AOI 01, Delineation, monitoring 4, version 2
- `EMSR811_AOI01_DEL_MONIT05_v2.zip`: AOI 01, Delineation, monitoring 5, version 2
- `EMSR811_AOI01_DEL_MONIT06_v1.zip`: AOI 01, Delineation, monitoring 6, version 1
- `EMSR811_AOI01_DEL_MONIT07_v1.zip`: AOI 01, Delineation, monitoring 7, version 1
- `EMSR811_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR811_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr811/emsr811-observed-event/collection.json).
