# EMSR847 Tropical Cyclone Melissa in the Caribbean: built-up areas and damage

The built-up areas and damage layers (`builtUpP`, `builtUpA`) of the Copernicus EMS Rapid Mapping activation [EMSR847](https://mapping.emergency.copernicus.eu/activations/EMSR847/), Tropical Cyclone Melissa in the Caribbean (Storm, Haiti, Cuba, Jamaica), merged over every AOI and product: 46 product package(s). The `aoi_number`, `product`, `monitoring_number` and `source_layer` columns name the origin of each row; a monitoring product maps the same area again at a later date. Values are copied unchanged, except that `area` and `elev` delivered as text are read as numbers. Credit: Copernicus Emergency Management Service (© 2025 European Union), EMSR847. Read [AGENTS.md](AGENTS.md) for the columns and a query.

## License

> Under Copernicus and Commission Delegated Regulations [ Regulation (EU) No 377/2014 and Commission Delegated Regulation (EU) No 1159/2013 ] the information produced by the Copernicus Emergency Management Service shall be made available to the public on a full, open and free-of-charge basis. However, under exceptional circumstances, dissemination restrictions may be imposed for security reasons or for the protection of third party rights.

Source: the Copernicus EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/), which also say: "Whenever anyone communicates to the public or distributes Copernicus EMS information and/or data such as maps or geospatial data they are required to inform the recipients about the source of that information and/or data by using the following reference". See [Regulation (EU) No 377/2014](https://eur-lex.europa.eu/eli/reg/2014/377/oj) and [Delegated Regulation (EU) No 1159/2013](https://eur-lex.europa.eu/eli/reg_del/2013/1159/oj).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR847. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR847] <AOI name> (AOI<nn>): <Product type>".

## Files

- `emsr847-built-up.parquet`: GeoParquet, the data.
- `emsr847-built-up.pmtiles`: vector tiles (layer `emsr847-built-up`).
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
| `obj_type` | large_string | Element type (manual section 4): the type of built-up, facility, transport, land-use or crisis element, coded as `<n>-<name>` from the manual's Annex 6; in image footprint layers `Image Footprint` or a not-analysed reason. |
| `name` | large_string | "name of the element, if any is available or exists" (manual 4.4.1). |
| `info` | large_string | "Ancillary attribute", the subtype of the element, coded as `<n>-<name>` from the manual's Annex 6 (manual 4.4.1). |
| `simplified` | large_string | Not in the 2020 manual. The EMS map styles (the SLD files in each package) class features on it for the map legend, with values such as `Local roads` and `Long-distance pipelines or lines`. |
| `det_method` | large_string | "methodology used to extract or derive the spatial information as defined by the categories: (1) photo-interpretation, (2) semi-automatic extraction, (3) automatic extraction, (4) modelling" (manual 4.3.1). |
| `notation` | large_string | "Any complementary information related to the dataset" (alias Comment, manual 4.3.1). In observed-event layers it names what the feature shows, for example `Flooded area`, `Flood trace`, `Burnt area`. |
| `or_src_id` | int64 | "foreign key (FK) whose values uniquely relate to the values of the primary key (src_id) of the SOURCE table. It indicates the data source used to extract the reference (pre-event) spatial information" (manual 4.2.3). |
| `dmg_src_id` | int64 | "foreign key (FK) whose values uniquely relate to the values of the primary key (src_id) of the SOURCE table. It indicates the data source used to extract the damage information" (manual 4.3.1). 997 means not applicable. |
| `cd_value` | large_string | "Change Detection Value": (0) New, (1) Changed, (2) No longer present, (3) Unchanged, or Not applicable (manual 4.3.2). |
| `real` | large_string | Building block extent: (1) real extent, (2) representation only (reduced to avoid an overlap with roads), or Not applicable (manual 4.4.1). |
| `or_src_name` | large_string | Added by this mirror from the package's `source` table, joined on `or_src_id`: the name (`source_nam`) of the data source used to extract the reference (pre-event) spatial information. |
| `or_src_date` | large_string | Added by this mirror from the package's `source` table, joined on `or_src_id`: the date, dd/mm/yyyy (`src_date`) of the data source used to extract the reference (pre-event) spatial information. |
| `or_src_time` | large_string | Added by this mirror from the package's `source` table, joined on `or_src_id`: the acquisition time, UTC (`source_tm`) of the data source used to extract the reference (pre-event) spatial information. |
| `or_src_resolution` | large_string | Added by this mirror from the package's `source` table, joined on `or_src_id`: the pixel size (`sensor_res`) of the data source used to extract the reference (pre-event) spatial information. |
| `or_src_phase` | large_string | Added by this mirror from the package's `source` table, joined on `or_src_id`: the event phase, Pre-event or Post-event (`eventphase`) of the data source used to extract the reference (pre-event) spatial information. |
| `dmg_src_name` | large_string | Added by this mirror from the package's `source` table, joined on `dmg_src_id`: the name (`source_nam`) of the data source used to extract the damage information. |
| `dmg_src_date` | large_string | Added by this mirror from the package's `source` table, joined on `dmg_src_id`: the date, dd/mm/yyyy (`src_date`) of the data source used to extract the damage information. |
| `dmg_src_time` | large_string | Added by this mirror from the package's `source` table, joined on `dmg_src_id`: the acquisition time, UTC (`source_tm`) of the data source used to extract the damage information. |
| `dmg_src_resolution` | large_string | Added by this mirror from the package's `source` table, joined on `dmg_src_id`: the pixel size (`sensor_res`) of the data source used to extract the damage information. |
| `dmg_src_phase` | large_string | Added by this mirror from the package's `source` table, joined on `dmg_src_id`: the event phase, Pre-event or Post-event (`eventphase`) of the data source used to extract the damage information. |
| `damage_gra` | large_string | "Damage Grading": "(1) destroyed, (2) damaged, (3) possibly damaged, (4) No visible damage, (5) Not Analysed (if no damage assessment was carried out)" (manual 4.4.1). In land-use layers of wildfire activations EMS uses burn severity classes instead (for example `Moderate damage`). |
| `geometry` | binary | Feature geometry, EPSG:4326 (WGS 84 longitude and latitude), as delivered. |
| `bbox` | struct<xmin: double, ymin: double, xmax: double, ymax: double> | Bounding box of the geometry (GeoParquet 1.1 covering column), added by this mirror. |

## Provenance

Read from the EMS Rapid Mapping API (`https://rapidmapping.emergency.copernicus.eu/backend/dashboard-api/public-activations/?code=EMSR847`) by `tools/fetch.py`, at most one request a second. Each delivered product package (zip) was downloaded from its `downloadPath`. `tools/stage.py` reads the GeoPackage of each package (the shapefiles in packages from before late 2023), keeps the geometry and values unchanged (no repair, EPSG:4326 as delivered; `area` and `elev` delivered as text, some with a decimal comma, are read as numbers), adds the origin columns, joins the package's source table on `or_src_id` and `dmg_src_id`, and writes Hilbert-ordered GeoParquet 1.1 with a bbox column. The row count must equal the sum of the source layers. PMTiles by tippecanoe (`tools/tile.py`). Map PDFs, imagery COGs and the summary spreadsheet in the packages are not mirrored. Source packages: `EMSR847_AOI01_REF_PRODUCT_v1.zip`, `EMSR847_AOI02_REF_PRODUCT_v1.zip`, `EMSR847_AOI03_REF_PRODUCT_v1.zip`, `EMSR847_AOI04_REF_PRODUCT_v1.zip`, `EMSR847_AOI13_GRA_MONIT01_v1.zip`, `EMSR847_AOI13_GRA_PRODUCT_v1.zip`, `EMSR847_AOI16_GRA_MONIT01_v1.zip`, `EMSR847_AOI16_GRA_MONIT02_v1.zip`, `EMSR847_AOI16_GRA_PRODUCT_v1.zip`, `EMSR847_AOI17_GRA_MONIT01_v2.zip`, `EMSR847_AOI17_GRA_MONIT02_v1.zip`, `EMSR847_AOI17_GRA_PRODUCT_v1.zip`, `EMSR847_AOI18_GRA_MONIT01_v1.zip`, `EMSR847_AOI18_GRA_PRODUCT_v1.zip`, `EMSR847_AOI19_GRA_MONIT01_v1.zip`, `EMSR847_AOI19_GRA_PRODUCT_v1.zip`, `EMSR847_AOI20_GRA_MONIT01_v2.zip`, `EMSR847_AOI20_GRA_MONIT02_v1.zip`, `EMSR847_AOI20_GRA_PRODUCT_v1.zip`, `EMSR847_AOI21_GRA_PRODUCT_v1.zip`, `EMSR847_AOI23_GRA_PRODUCT_v1.zip`, `EMSR847_AOI24_GRA_MONIT01_v1.zip`, `EMSR847_AOI24_GRA_PRODUCT_v1.zip`, `EMSR847_AOI25_GRA_PRODUCT_v1.zip`, `EMSR847_AOI26_GRA_MONIT01_v1.zip`, `EMSR847_AOI26_GRA_MONIT02_v1.zip`, `EMSR847_AOI26_GRA_PRODUCT_v1.zip`, `EMSR847_AOI27_GRA_MONIT01_v1.zip`, `EMSR847_AOI27_GRA_PRODUCT_v2.zip`, `EMSR847_AOI28_GRA_PRODUCT_v2.zip`, `EMSR847_AOI29_GRA_MONIT01_v1.zip`, `EMSR847_AOI29_GRA_PRODUCT_v1.zip`, `EMSR847_AOI30_GRA_MONIT01_v1.zip`, `EMSR847_AOI30_GRA_PRODUCT_v1.zip`, `EMSR847_AOI31_GRA_MONIT01_v1.zip`, `EMSR847_AOI31_GRA_PRODUCT_v1.zip`, `EMSR847_AOI32_GRA_MONIT01_v1.zip`, `EMSR847_AOI32_GRA_PRODUCT_v1.zip`, `EMSR847_AOI33_GRA_PRODUCT_v1.zip`, `EMSR847_AOI34_GRA_PRODUCT_v1.zip`, `EMSR847_AOI35_GRA_PRODUCT_v1.zip`, `EMSR847_AOI36_GRA_PRODUCT_v1.zip`, `EMSR847_AOI37_GRA_MONIT01_v1.zip`, `EMSR847_AOI37_GRA_PRODUCT_v1.zip`, `EMSR847_AOI38_GRA_PRODUCT_v1.zip`, `EMSR847_AOI39_GRA_PRODUCT_v1.zip`.

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr847/emsr847-built-up/collection.json).
