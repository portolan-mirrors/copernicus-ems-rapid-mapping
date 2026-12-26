# EMSR798 Earthquakes in Myanmar: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR798](https://mapping.emergency.copernicus.eu/activations/EMSR798/), Earthquakes in Myanmar (Earthquake, Myanmar), merged over every AOI and product: 82 product package(s). The `aoi_number`, `product`, `monitoring_number` and `source_layer` columns name the origin of each row; a monitoring product maps the same area again at a later date. Values are copied unchanged, except that `area` and `elev` delivered as text are read as numbers. Credit: Copernicus Emergency Management Service (© 2025 European Union), EMSR798. Read [AGENTS.md](AGENTS.md) for the columns and a query.

## License

> Under Copernicus and Commission Delegated Regulations [ Regulation (EU) No 377/2014 and Commission Delegated Regulation (EU) No 1159/2013 ] the information produced by the Copernicus Emergency Management Service shall be made available to the public on a full, open and free-of-charge basis. However, under exceptional circumstances, dissemination restrictions may be imposed for security reasons or for the protection of third party rights.

Source: the Copernicus EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/), which also say: "Whenever anyone communicates to the public or distributes Copernicus EMS information and/or data such as maps or geospatial data they are required to inform the recipients about the source of that information and/or data by using the following reference". See [Regulation (EU) No 377/2014](https://eur-lex.europa.eu/eli/reg/2014/377/oj) and [Delegated Regulation (EU) No 1159/2013](https://eur-lex.europa.eu/eli/reg_del/2013/1159/oj).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR798. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR798] <AOI name> (AOI<nn>): <Product type>".

## Files

- `emsr798-analysis-extent.parquet`: GeoParquet, the data.
- `emsr798-analysis-extent.pmtiles`: vector tiles (layer `emsr798-analysis-extent`).
- `styles/default.json`: the default MapLibre style.

## Columns

| Column | Type | Meaning |
|---|---|---|
| `activation` | large_string | Activation code (EMSR number) of the product package. Added by this mirror. |
| `aoi_number` | int64 | Number of the area of interest (AOI) inside the activation. Added by this mirror from the API. |
| `aoi_name` | large_string | Name of the AOI, as the API gives it. Added by this mirror. |
| `product_type` | large_string | Product type, from the API: FEP = First Estimate, DEL = Delineation, GRA = Grading, REF = Reference (quoted from the API description). A few activations also have GRM, ground movement, which the API description does not list; that meaning comes from its packages (`groundMovementA` layers). Added by this mirror. |
| `product` | large_string | Product of the package, from its file name: `DEL_PRODUCT`, `GRA_PRODUCT`, `FEP_PRODUCT` for the first product, `DEL_MONIT01`, `GRA_MONIT02`, ... for monitoring products. Added by this mirror. |
| `monitoring_number` | int64 | Monitoring number of the product, 0 for the first product (API `monitoringNumber`). Added by this mirror. |
| `product_version` | int64 | Version number of the product package (API `version.number`); the API serves the latest version only. Added by this mirror. |
| `source_layer` | large_string | EMS layer the row comes from, without the package prefix and version (for example `observedEventA`; the last letter is A = area, L = line, P = point). Added by this mirror. |
| `source_file` | large_string | Name of the product package (zip) the row comes from. Added by this mirror. |
| `emsr_id` | large_string | "unique activation code assigned by Copernicus EMS Rapid Mapping" (manual 4.2.2). |
| `glide_no` | large_string | "a globally common Unique ID code for disasters" (GLIDE number), or `Not Applicable` (manual 4.2.2). |
| `area_id` | large_string | "ID assigned to the map set" (area of interest ID, manual 4.2.2). |
| `locality` | large_string | "name given to the map set, usually the name of the largest populated area inside the area of interest" (manual 4.2.2). |
| `map_type` | large_string | "type of product requested" (reference, first estimate, delineation, grading, and their monitoring products; manual 4.2.2). |
| `obj_type` | large_string | Element type (manual section 4): the type of built-up, facility, transport, land-use or crisis element, coded as `<n>-<name>` from the manual's Annex 6; in image footprint layers `Image Footprint` or a not-analysed reason. |
| `or_src_id` | int64 | "foreign key (FK) whose values uniquely relate to the values of the primary key (src_id) of the SOURCE table. It indicates the data source used to extract the reference (pre-event) spatial information" (manual 4.2.3). |
| `or_src_name` | large_string | Added by this mirror from the package's `source` table, joined on `or_src_id`: the name (`source_nam`) of the data source used to extract the reference (pre-event) spatial information. |
| `or_src_date` | large_string | Added by this mirror from the package's `source` table, joined on `or_src_id`: the date, dd/mm/yyyy (`src_date`) of the data source used to extract the reference (pre-event) spatial information. |
| `or_src_time` | large_string | Added by this mirror from the package's `source` table, joined on `or_src_id`: the acquisition time, UTC (`source_tm`) of the data source used to extract the reference (pre-event) spatial information. |
| `or_src_resolution` | large_string | Added by this mirror from the package's `source` table, joined on `or_src_id`: the pixel size (`sensor_res`) of the data source used to extract the reference (pre-event) spatial information. |
| `or_src_phase` | large_string | Added by this mirror from the package's `source` table, joined on `or_src_id`: the event phase, Pre-event or Post-event (`eventphase`) of the data source used to extract the reference (pre-event) spatial information. |
| `geometry` | binary | Feature geometry, EPSG:4326 (WGS 84 longitude and latitude), as delivered. |
| `bbox` | struct<xmin: double, ymin: double, xmax: double, ymax: double> | Bounding box of the geometry (GeoParquet 1.1 covering column), added by this mirror. |

## Provenance

Read from the EMS Rapid Mapping API (`https://rapidmapping.emergency.copernicus.eu/backend/dashboard-api/public-activations/?code=EMSR798`) by `tools/fetch.py`, at most one request a second. Each delivered product package (zip) was downloaded from its `downloadPath`. `tools/stage.py` reads the GeoPackage of each package (the shapefiles in packages from before late 2023), keeps the geometry and values unchanged (no repair, EPSG:4326 as delivered; `area` and `elev` delivered as text, some with a decimal comma, are read as numbers), adds the origin columns, joins the package's source table on `or_src_id` and `dmg_src_id`, and writes Hilbert-ordered GeoParquet 1.1 with a bbox column. The row count must equal the sum of the source layers. PMTiles by tippecanoe (`tools/tile.py`). Map PDFs, imagery COGs and the summary spreadsheet in the packages are not mirrored. Source packages: `EMSR798_AOI01_GRA_PRODUCT_v1.zip`, `EMSR798_AOI02_GRA_PRODUCT_v1.zip`, `EMSR798_AOI03_GRA_PRODUCT_v3.zip`, `EMSR798_AOI04_GRA_PRODUCT_v2.zip`, `EMSR798_AOI05_GRA_PRODUCT_v3.zip`, `EMSR798_AOI06_GRA_PRODUCT_v1.zip`, `EMSR798_AOI07_GRA_PRODUCT_v2.zip`, `EMSR798_AOI08_GRA_PRODUCT_v1.zip`, `EMSR798_AOI09_GRA_PRODUCT_v1.zip`, `EMSR798_AOI10_GRA_PRODUCT_v2.zip`, `EMSR798_AOI11_GRA_PRODUCT_v1.zip`, `EMSR798_AOI12_GRA_PRODUCT_v2.zip`, `EMSR798_AOI13_GRA_PRODUCT_v1.zip`, `EMSR798_AOI14_GRA_PRODUCT_v1.zip`, `EMSR798_AOI15_GRA_PRODUCT_v1.zip`, `EMSR798_AOI16_GRA_PRODUCT_v1.zip`, `EMSR798_AOI17_GRA_PRODUCT_v1.zip`, `EMSR798_AOI18_GRA_PRODUCT_v1.zip`, `EMSR798_AOI19_GRA_PRODUCT_v1.zip`, `EMSR798_AOI25_GRA_PRODUCT_v2.zip`, `EMSR798_AOI26_GRA_PRODUCT_v2.zip`, `EMSR798_AOI28_DEL_PRODUCT_v2.zip`, `EMSR798_AOI29_REF_PRODUCT_v1.zip`, `EMSR798_AOI30_REF_PRODUCT_v2.zip`, `EMSR798_AOI31_GRA_MONIT01_v1.zip`, `EMSR798_AOI31_GRA_PRODUCT_v1.zip`, `EMSR798_AOI31_REF_PRODUCT_v1.zip`, `EMSR798_AOI32_GRA_PRODUCT_v1.zip`, `EMSR798_AOI32_REF_PRODUCT_v1.zip`, `EMSR798_AOI33_GRA_PRODUCT_v1.zip`, `EMSR798_AOI33_REF_PRODUCT_v1.zip`, `EMSR798_AOI34_GRA_PRODUCT_v1.zip`, `EMSR798_AOI34_REF_PRODUCT_v1.zip`, `EMSR798_AOI35_GRA_PRODUCT_v1.zip`, `EMSR798_AOI35_REF_PRODUCT_v1.zip`, `EMSR798_AOI36_GRA_PRODUCT_v1.zip`, `EMSR798_AOI36_REF_PRODUCT_v1.zip`, `EMSR798_AOI37_GRA_MONIT01_v1.zip`, `EMSR798_AOI37_GRA_PRODUCT_v1.zip`, `EMSR798_AOI37_REF_PRODUCT_v2.zip`, `EMSR798_AOI38_GRA_PRODUCT_v1.zip`, `EMSR798_AOI38_REF_PRODUCT_v1.zip`, `EMSR798_AOI39_GRA_MONIT01_v1.zip`, `EMSR798_AOI39_GRA_PRODUCT_v2.zip`, `EMSR798_AOI39_REF_PRODUCT_v1.zip`, `EMSR798_AOI40_GRA_MONIT01_v2.zip`, `EMSR798_AOI40_GRA_PRODUCT_v1.zip`, `EMSR798_AOI40_REF_PRODUCT_v1.zip`, `EMSR798_AOI41_REF_PRODUCT_v1.zip`, `EMSR798_AOI42_REF_PRODUCT_v1.zip`, `EMSR798_AOI43_GRA_PRODUCT_v1.zip`, `EMSR798_AOI43_REF_PRODUCT_v1.zip`, `EMSR798_AOI44_GRA_PRODUCT_v3.zip`, `EMSR798_AOI44_REF_PRODUCT_v2.zip`, `EMSR798_AOI45_GRA_MONIT01_v1.zip`, `EMSR798_AOI45_GRA_PRODUCT_v1.zip`, `EMSR798_AOI45_REF_PRODUCT_v1.zip`, `EMSR798_AOI46_GRA_MONIT01_v1.zip`, `EMSR798_AOI46_GRA_PRODUCT_v1.zip`, `EMSR798_AOI46_REF_PRODUCT_v1.zip`, `EMSR798_AOI47_GRA_PRODUCT_v1.zip`, `EMSR798_AOI47_REF_PRODUCT_v1.zip`, `EMSR798_AOI48_REF_PRODUCT_v1.zip`, `EMSR798_AOI49_GRA_PRODUCT_v1.zip`, `EMSR798_AOI49_REF_PRODUCT_v2.zip`, `EMSR798_AOI50_GRA_PRODUCT_v1.zip`, `EMSR798_AOI50_REF_PRODUCT_v1.zip`, `EMSR798_AOI51_GRA_PRODUCT_v1.zip`, `EMSR798_AOI51_REF_PRODUCT_v1.zip`, `EMSR798_AOI52_GRA_PRODUCT_v2.zip`, `EMSR798_AOI52_REF_PRODUCT_v2.zip`, `EMSR798_AOI53_GRA_PRODUCT_v1.zip`, `EMSR798_AOI53_REF_PRODUCT_v1.zip`, `EMSR798_AOI54_GRA_PRODUCT_v1.zip`, `EMSR798_AOI54_REF_PRODUCT_v1.zip`, `EMSR798_AOI55_GRA_PRODUCT_v2.zip`, `EMSR798_AOI55_REF_PRODUCT_v1.zip`, `EMSR798_AOI56_GRA_MONIT01_v1.zip`, `EMSR798_AOI56_GRA_PRODUCT_v1.zip`, `EMSR798_AOI56_REF_PRODUCT_v1.zip`, `EMSR798_AOI57_GRA_PRODUCT_v1.zip`, `EMSR798_AOI57_REF_PRODUCT_v1.zip`.

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr798/emsr798-analysis-extent/collection.json).
