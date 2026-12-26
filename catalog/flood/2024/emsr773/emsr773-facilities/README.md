# EMSR773 Flood in Valencia Region, Spain: facilities

The facilities layers (`facilitiesA`, `facilitiesL`) of the Copernicus EMS Rapid Mapping activation [EMSR773](https://mapping.emergency.copernicus.eu/activations/EMSR773/), Flood in Valencia Region, Spain (Flood, Spain): 415 features from 18 product package(s), AOI 03 Horta Sud, 05 Letur, 09 Chera, 10 Cheste, 13 Monserrat, 14 Alcudia, 15 Alhaurin de la Torre, 17 Alzira, 18 Alginet, 19 Llombai, 22 Bunol, 26 Siete Aguas, 27 Requena, 28 Pedralba, 29 El Mas del Moro, 33 Sot de Chera, 36 Paterna. Rows by `damage_gra`: Possibly damaged (282), Damaged (123), Destroyed (10). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR773. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR773] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr773-facilities.parquet` (GeoParquet), `emsr773-facilities.pmtiles` (tiles, layer `emsr773-facilities`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesA` (312), `facilitiesL` (103) |
| `product_type` | `GRA` (415) |
| `notation` | `Not Applicable` (415) |
| `det_method` | `Photo-interpretation` (415) |
| `damage_gra` | `Possibly damaged` (282), `Damaged` (123), `Destroyed` (10) |
| `obj_type` | `24-Other Civil Engineering Works` (297), `22-Pipelines, Communication and Electricity Lines` (101), `215-Harbours, waterways, dams and other waterworks` (12), `23-Complex Constructions on Industrial Sites` (5) |
| `info` | `2412-Other sport and recreation constructions` (219), `2411-Sports grounds` (66), `2224-Local electricity and telecommunication cables` (55), `2214-Long-distance electricity lines` (43) |
| `dmg_src_name` | `GeoEye-1` (224), `Plane Imagery` (134), `Pleiades-1A-1B` (55), `Drone Imagery` (2) |
| `or_src_name` | `Open Street Map` (366), `ESRI World Imagery` (43), `CLC` (3), `WorldView-2` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR773 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR773_AOI03_GRA_PRODUCT_v2.zip`: AOI 03, Grading, first product, version 2
- `EMSR773_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR773_AOI09_GRA_PRODUCT_v1.zip`: AOI 09, Grading, first product, version 1
- `EMSR773_AOI10_GRA_PRODUCT_v1.zip`: AOI 10, Grading, first product, version 1
- `EMSR773_AOI13_GRA_PRODUCT_v1.zip`: AOI 13, Grading, first product, version 1
- `EMSR773_AOI14_GRA_MONIT01_v1.zip`: AOI 14, Grading, monitoring 1, version 1
- `EMSR773_AOI14_GRA_PRODUCT_v1.zip`: AOI 14, Grading, first product, version 1
- `EMSR773_AOI15_GRA_PRODUCT_v1.zip`: AOI 15, Grading, first product, version 1
- `EMSR773_AOI17_GRA_PRODUCT_v2.zip`: AOI 17, Grading, first product, version 2
- `EMSR773_AOI18_GRA_PRODUCT_v1.zip`: AOI 18, Grading, first product, version 1
- `EMSR773_AOI19_GRA_PRODUCT_v1.zip`: AOI 19, Grading, first product, version 1
- `EMSR773_AOI22_GRA_PRODUCT_v1.zip`: AOI 22, Grading, first product, version 1
- `EMSR773_AOI26_GRA_PRODUCT_v1.zip`: AOI 26, Grading, first product, version 1
- `EMSR773_AOI27_GRA_PRODUCT_v1.zip`: AOI 27, Grading, first product, version 1
- `EMSR773_AOI28_GRA_PRODUCT_v1.zip`: AOI 28, Grading, first product, version 1
- `EMSR773_AOI29_GRA_PRODUCT_v1.zip`: AOI 29, Grading, first product, version 1
- `EMSR773_AOI33_GRA_PRODUCT_v1.zip`: AOI 33, Grading, first product, version 1
- `EMSR773_AOI36_GRA_PRODUCT_v2.zip`: AOI 36, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr773/emsr773-facilities/collection.json).
