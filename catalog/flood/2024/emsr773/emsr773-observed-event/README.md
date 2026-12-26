# EMSR773 Flood in Valencia Region, Spain: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`, `maximumFloodExtentA`, `observedEventP`) of the Copernicus EMS Rapid Mapping activation [EMSR773](https://mapping.emergency.copernicus.eu/activations/EMSR773/), Flood in Valencia Region, Spain (Flood, Spain): 26,218 features from 38 product package(s), AOI 01 Valencia province, 02 Plana de Utiel, 03 Horta Sud, 04 Algemesi, 05 Letur, 06 Castellon province, 07 Fuenterrobles, 08 Caudete de las Fuentes, 09 Chera, 10 Cheste, 11 Yatova, 12 Godelleta, 13 Monserrat, 14 Alcudia, 15 Alhaurin de la Torre, 16 Benicull de Xuquer, 17 Alzira, 18 Alginet, 19 Llombai, 20 Montroi, 21 Turis, 22 Bunol, 26 Siete Aguas, 27 Requena, 28 Pedralba, 29 El Mas del Moro, 30 Valencia Sud, 31 Cases Del Riu, 33 Sot de Chera, 34 Camporrobles, 35 Alcasser, 36 Paterna. Rows by `source_layer`: floodDepthA (14,350), observedEventA (8,173), maximumFloodExtentA (3,692), and 1 more values (3 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR773. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR773] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr773-observed-event.parquet` (GeoParquet), `emsr773-observed-event.pmtiles` (tiles, layer `emsr773-observed-event`), `styles/default.json`.

## Columns

24 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `aream2`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`. EMS publishes no meaning for `aream2`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (14,350), `observedEventA` (8,173), `maximumFloodExtentA` (3,692), `observedEventP` (3) |
| `product_type` | `DEL` (22,816), `GRA` (3,402) |
| `event_type` | `<null>` (14,350), `5-Flood` (11,784), `6-Mass Movement` (84) |
| `obj_desc` | `Estimated Flood Depth` (14,350), `Flash flood` (8,191), `Riverine flood` (3,593), `Mudflow` (60) |
| `notation` | `<null>` (14,350), `Flooded area` (4,922), `Maximum flood extent` (3,692), `Flood trace` (3,156) |
| `det_method` | `Semi-automatic extraction` (22,948), `Photo-interpretation` (3,270) |
| `dmg_src_name` | `Not Applicable` (18,042), `GeoEye-1` (3,027), `Sentinel-2` (1,526), `Plane Imagery` (1,174) |
| `value` | `<null>` (11,868), `Below 0.50` (6,155), `0.50 - 1.00` (3,961), `1.00 - 2.00` (2,559) |

## Provenance

From the EMS Rapid Mapping API record of EMSR773 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR773_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR773_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR773_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR773_AOI01_DEL_MONIT04_v1.zip`: AOI 01, Delineation, monitoring 4, version 1
- `EMSR773_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR773_AOI02_DEL_PRODUCT_v2.zip`: AOI 02, Delineation, first product, version 2
- `EMSR773_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1
- `EMSR773_AOI03_GRA_PRODUCT_v2.zip`: AOI 03, Grading, first product, version 2
- `EMSR773_AOI04_DEL_PRODUCT_v1.zip`: AOI 04, Delineation, first product, version 1
- `EMSR773_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR773_AOI06_DEL_MONIT01_v1.zip`: AOI 06, Delineation, monitoring 1, version 1
- `EMSR773_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1
- `EMSR773_AOI08_GRA_PRODUCT_v1.zip`: AOI 08, Grading, first product, version 1
- `EMSR773_AOI09_GRA_PRODUCT_v1.zip`: AOI 09, Grading, first product, version 1
- `EMSR773_AOI10_GRA_PRODUCT_v1.zip`: AOI 10, Grading, first product, version 1
- `EMSR773_AOI11_DEL_PRODUCT_v1.zip`: AOI 11, Delineation, first product, version 1
- `EMSR773_AOI12_GRA_PRODUCT_v1.zip`: AOI 12, Grading, first product, version 1
- `EMSR773_AOI13_GRA_PRODUCT_v1.zip`: AOI 13, Grading, first product, version 1
- `EMSR773_AOI14_GRA_MONIT01_v1.zip`: AOI 14, Grading, monitoring 1, version 1
- `EMSR773_AOI14_GRA_PRODUCT_v1.zip`: AOI 14, Grading, first product, version 1
- `EMSR773_AOI15_GRA_PRODUCT_v1.zip`: AOI 15, Grading, first product, version 1
- `EMSR773_AOI16_GRA_PRODUCT_v1.zip`: AOI 16, Grading, first product, version 1
- `EMSR773_AOI17_GRA_PRODUCT_v2.zip`: AOI 17, Grading, first product, version 2
- `EMSR773_AOI18_GRA_PRODUCT_v1.zip`: AOI 18, Grading, first product, version 1
- `EMSR773_AOI19_GRA_PRODUCT_v1.zip`: AOI 19, Grading, first product, version 1
- `EMSR773_AOI20_GRA_PRODUCT_v1.zip`: AOI 20, Grading, first product, version 1
- `EMSR773_AOI21_GRA_PRODUCT_v1.zip`: AOI 21, Grading, first product, version 1
- `EMSR773_AOI22_GRA_PRODUCT_v1.zip`: AOI 22, Grading, first product, version 1
- `EMSR773_AOI26_GRA_PRODUCT_v1.zip`: AOI 26, Grading, first product, version 1
- `EMSR773_AOI27_GRA_PRODUCT_v1.zip`: AOI 27, Grading, first product, version 1
- `EMSR773_AOI28_GRA_PRODUCT_v1.zip`: AOI 28, Grading, first product, version 1
- `EMSR773_AOI29_GRA_PRODUCT_v1.zip`: AOI 29, Grading, first product, version 1
- `EMSR773_AOI30_GRA_PRODUCT_v1.zip`: AOI 30, Grading, first product, version 1
- `EMSR773_AOI31_GRA_PRODUCT_v1.zip`: AOI 31, Grading, first product, version 1
- `EMSR773_AOI33_GRA_PRODUCT_v1.zip`: AOI 33, Grading, first product, version 1
- `EMSR773_AOI34_GRA_PRODUCT_v1.zip`: AOI 34, Grading, first product, version 1
- `EMSR773_AOI35_GRA_PRODUCT_v1.zip`: AOI 35, Grading, first product, version 1
- `EMSR773_AOI36_GRA_PRODUCT_v2.zip`: AOI 36, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr773/emsr773-observed-event/collection.json).
