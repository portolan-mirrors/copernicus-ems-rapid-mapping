# EMSR659 Flood in Emilia-Romagna, Italy: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`) of the Copernicus EMS Rapid Mapping activation [EMSR659](https://mapping.emergency.copernicus.eu/activations/EMSR659/), Flood in Emilia-Romagna, Italy (Flood, Italy): 1,209 features from 12 product package(s), AOI 01 Spazzate-Sassatelli, 02 Lamone-Faenza, 03 Bagnacavallo, 04 Idice-Molinella, 05 Modigliana, 06 Fontanelice, 07 Pianoro. Rows by `notation`: null on 15; Flooded area (898), Flood trace (282), Not Applicable (12), and 1 more values (2 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR659. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR659] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr659-observed-event.parquet` (GeoParquet), `emsr659-observed-event.pmtiles` (tiles, layer `emsr659-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (1,207), `observedEventP` (2) |
| `product_type` | `GRA` (800), `DEL` (408), `FEP` (1) |
| `event_type` | `5-Flood` (1,182), `<null>` (15), `6-Mass Movement` (12) |
| `obj_desc` | `Riverine flood` (1,181), `<null>` (15), `Landslide` (12), `Flash flood` (1) |
| `notation` | `Flooded area` (898), `Flood trace` (282), `<null>` (15), `Not Applicable` (12) |
| `det_method` | `Semi-automatic extraction` (960), `Photo-interpretation` (234), `<null>` (15) |
| `dmg_src_name` | `Aerial Imagery` (568), `Pleiades-1A-1B` (401), `PAZ-1` (224), `<null>` (15) |

## Provenance

From the EMS Rapid Mapping API record of EMSR659 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR659_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR659_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2
- `EMSR659_AOI02_DEL_PRODUCT_v2.zip`: AOI 02, Delineation, first product, version 2
- `EMSR659_AOI02_GRA_PRODUCT_v2.zip`: AOI 02, Grading, first product, version 2
- `EMSR659_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1
- `EMSR659_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR659_AOI04_DEL_PRODUCT_v1.zip`: AOI 04, Delineation, first product, version 1
- `EMSR659_AOI04_FEP_PRODUCT_v1.zip`: AOI 04, First Estimate, first product, version 1
- `EMSR659_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR659_AOI05_GRA_PRODUCT_v2.zip`: AOI 05, Grading, first product, version 2
- `EMSR659_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1
- `EMSR659_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr659/emsr659-observed-event/collection.json).
