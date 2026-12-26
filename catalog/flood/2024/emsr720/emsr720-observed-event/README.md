# EMSR720 Flood in Rio Grande Do Sul State, Brazil: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`, `maximumFloodExtentA`, `observedEventP`) of the Copernicus EMS Rapid Mapping activation [EMSR720](https://mapping.emergency.copernicus.eu/activations/EMSR720/), Flood in Rio Grande Do Sul State, Brazil (Flood, Brazil): 11,709 features from 15 product package(s), AOI 01 Guapore, 02 Encantado, 03 Roca Sales, 04 Das Antas Dam, 05 Santa Tereza. Rows by `source_layer`: floodDepthA (9,409), observedEventA (1,987), maximumFloodExtentA (312), and 1 more values (1 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR720. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR720] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr720-observed-event.parquet` (GeoParquet), `emsr720-observed-event.pmtiles` (tiles, layer `emsr720-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (9,409), `observedEventA` (1,987), `maximumFloodExtentA` (312), `observedEventP` (1) |
| `product_type` | `DEL` (10,354), `GRA` (1,355) |
| `event_type` | `<null>` (9,409), `5-Flood` (1,803), `6-Mass Movement` (497) |
| `obj_desc` | `Estimated Flood Depth` (9,409), `Riverine flood` (1,803), `Landslide` (497) |
| `notation` | `<null>` (9,409), `Flooded area` (1,235), `Not Applicable` (497), `Maximum flood extent` (312) |
| `det_method` | `Semi-automatic extraction` (10,355), `Photo-interpretation` (1,354) |
| `dmg_src_name` | `Not Applicable` (9,721), `Pleiades Neo` (978), `RADARSAT-2` (313), `PAZ-1` (206) |
| `value` | `0.50 - 1.00` (3,445), `1.00 - 2.00` (2,458), `<null>` (2,300), `Below 0.50` (2,028) |

## Provenance

From the EMS Rapid Mapping API record of EMSR720 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR720_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR720_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR720_AOI01_GRA_MONIT01_v1.zip`: AOI 01, Grading, monitoring 1, version 1
- `EMSR720_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR720_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR720_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR720_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR720_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1
- `EMSR720_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR720_AOI04_GRA_MONIT01_v1.zip`: AOI 04, Grading, monitoring 1, version 1
- `EMSR720_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR720_AOI05_DEL_MONIT01_v1.zip`: AOI 05, Delineation, monitoring 1, version 1
- `EMSR720_AOI05_DEL_PRODUCT_v1.zip`: AOI 05, Delineation, first product, version 1
- `EMSR720_AOI05_GRA_MONIT01_v3.zip`: AOI 05, Grading, monitoring 1, version 3
- `EMSR720_AOI05_GRA_PRODUCT_v2.zip`: AOI 05, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr720/emsr720-observed-event/collection.json).
