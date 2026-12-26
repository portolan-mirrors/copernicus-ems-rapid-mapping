# EMSR664 Flood in Italy: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `previousObservedEventA`, `observedEventP`) of the Copernicus EMS Rapid Mapping activation [EMSR664](https://mapping.emergency.copernicus.eu/activations/EMSR664/), Flood in Italy (Flood, Italy): 9,604 features from 12 product package(s), AOI 01 Forlì, 02 Lugo, 03 Castel Bolognese, 04 Faenza, 05 Cesena, 06 Budrio, 07 Ravenna, 08 Montalbano. Rows by `notation`: Flooded area (6,035), Previous flooded area (3,254), Flood trace (299), and 2 more values (16 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR664. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR664] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr664-observed-event.parquet` (GeoParquet), `emsr664-observed-event.pmtiles` (tiles, layer `emsr664-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (6,347), `previousObservedEventA` (3,254), `observedEventP` (3) |
| `product_type` | `DEL` (7,753), `GRA` (1,851) |
| `event_type` | `5-Flood` (9,591), `6-Mass Movement` (13) |
| `obj_desc` | `Riverine flood` (7,957), `Flash flood` (1,634), `Landslide` (13) |
| `notation` | `Flooded area` (6,035), `Previous flooded area` (3,254), `Flood trace` (299), `Not Applicable` (13) |
| `det_method` | `Semi-automatic extraction` (9,387), `Photo-interpretation` (217) |
| `dmg_src_name` | `COSMO-SkyMed` (3,551), `PAZ-1` (3,278), `SPOT-6-7` (1,570), `RADARSAT-2` (924) |

## Provenance

From the EMS Rapid Mapping API record of EMSR664 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR664_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR664_AOI01_DEL_MONIT02_v2.zip`: AOI 01, Delineation, monitoring 2, version 2
- `EMSR664_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR664_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR664_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2
- `EMSR664_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR664_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR664_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR664_AOI05_GRA_PRODUCT_v2.zip`: AOI 05, Grading, first product, version 2
- `EMSR664_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1
- `EMSR664_AOI07_GRA_PRODUCT_v2.zip`: AOI 07, Grading, first product, version 2
- `EMSR664_AOI08_GRA_PRODUCT_v1.zip`: AOI 08, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr664/emsr664-observed-event/collection.json).
