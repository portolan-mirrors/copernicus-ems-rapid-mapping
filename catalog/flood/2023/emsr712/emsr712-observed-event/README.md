# EMSR712 Flood in Lower Saxony region, Germany: observed event (hazard extent)

The observed event (hazard extent) layers (`waterDepthA`, `maximumWaterExtentA`, `waterExtentA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR712](https://mapping.emergency.copernicus.eu/activations/EMSR712/), Flood in Lower Saxony region, Germany (Flood, Germany), merged over every AOI and product: 71 product package(s). The `aoi_number`, `product`, `monitoring_number` and `source_layer` columns name the origin of each row; a monitoring product maps the same area again at a later date. Values are copied unchanged, except that `area` and `elev` delivered as text are read as numbers. Credit: Copernicus Emergency Management Service (© 2023 European Union), EMSR712. Read [AGENTS.md](AGENTS.md) for the columns and a query.

## License

> Under Copernicus and Commission Delegated Regulations [ Regulation (EU) No 377/2014 and Commission Delegated Regulation (EU) No 1159/2013 ] the information produced by the Copernicus Emergency Management Service shall be made available to the public on a full, open and free-of-charge basis. However, under exceptional circumstances, dissemination restrictions may be imposed for security reasons or for the protection of third party rights.

Source: the Copernicus EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/), which also say: "Whenever anyone communicates to the public or distributes Copernicus EMS information and/or data such as maps or geospatial data they are required to inform the recipients about the source of that information and/or data by using the following reference". See [Regulation (EU) No 377/2014](https://eur-lex.europa.eu/eli/reg/2014/377/oj) and [Delegated Regulation (EU) No 1159/2013](https://eur-lex.europa.eu/eli/reg_del/2013/1159/oj).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR712. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR712] <AOI name> (AOI<nn>): <Product type>".

## Files

- `emsr712-observed-event.parquet`: GeoParquet, the data.
- `emsr712-observed-event.pmtiles`: vector tiles (layer `emsr712-observed-event`).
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
| `event_type` | large_string | "type of crisis or disaster event" (manual 4.3.1), coded as `<n>-<name>`, for example `5-Flood`; the list is the manual's adjusted EM-DAT classification (Annex 6). |
| `obj_desc` | large_string | "subtype of crisis or disaster event" (manual 4.3.1), for example `Riverine flood`. |
| `det_method` | large_string | "methodology used to extract or derive the spatial information as defined by the categories: (1) photo-interpretation, (2) semi-automatic extraction, (3) automatic extraction, (4) modelling" (manual 4.3.1). |
| `notation` | large_string | "Any complementary information related to the dataset" (alias Comment, manual 4.3.1). In observed-event layers it names what the feature shows, for example `Flooded area`, `Flood trace`, `Burnt area`. |
| `dmg_src_id` | int64 | "foreign key (FK) whose values uniquely relate to the values of the primary key (src_id) of the SOURCE table. It indicates the data source used to extract the damage information" (manual 4.3.1). 997 means not applicable. |
| `area` | double | "Area Affected by the Event", "area expressed in hectare" (manual 4.3.1). A few packages store it as text with a decimal comma; the mirror reads those as numbers. |
| `dmg_src_name` | large_string | Added by this mirror from the package's `source` table, joined on `dmg_src_id`: the name (`source_nam`) of the data source used to extract the damage information. |
| `dmg_src_date` | large_string | Added by this mirror from the package's `source` table, joined on `dmg_src_id`: the date, dd/mm/yyyy (`src_date`) of the data source used to extract the damage information. |
| `dmg_src_time` | large_string | Added by this mirror from the package's `source` table, joined on `dmg_src_id`: the acquisition time, UTC (`source_tm`) of the data source used to extract the damage information. |
| `dmg_src_resolution` | large_string | Added by this mirror from the package's `source` table, joined on `dmg_src_id`: the pixel size (`sensor_res`) of the data source used to extract the damage information. |
| `dmg_src_phase` | large_string | Added by this mirror from the package's `source` table, joined on `dmg_src_id`: the event phase, Pre-event or Post-event (`eventphase`) of the data source used to extract the damage information. |
| `value` | large_string | In flood depth layers (`floodDepthA`, and `waterDepthA` in 2023), the water depth class in metres, for example `0.50 - 1.00`. The 2020 manual does not describe these layers; this meaning comes from the layer name and its values. In `groundMovementA` (ground movement products, `GRM`), the line-of-sight displacement class, for example `0 to 0.05`; the package does not state the unit. Null in other layers. |
| `geometry` | binary | Feature geometry, EPSG:4326 (WGS 84 longitude and latitude), as delivered. |
| `bbox` | struct<xmin: double, ymin: double, xmax: double, ymax: double> | Bounding box of the geometry (GeoParquet 1.1 covering column), added by this mirror. |

## Provenance

Read from the EMS Rapid Mapping API (`https://rapidmapping.emergency.copernicus.eu/backend/dashboard-api/public-activations/?code=EMSR712`) by `tools/fetch.py`, at most one request a second. Each delivered product package (zip) was downloaded from its `downloadPath`. `tools/stage.py` reads the GeoPackage of each package (the shapefiles in packages from before late 2023), keeps the geometry and values unchanged (no repair, EPSG:4326 as delivered; `area` and `elev` delivered as text, some with a decimal comma, are read as numbers), adds the origin columns, joins the package's source table on `or_src_id` and `dmg_src_id`, and writes Hilbert-ordered GeoParquet 1.1 with a bbox column. The row count must equal the sum of the source layers. PMTiles by tippecanoe (`tools/tile.py`). Map PDFs, imagery COGs and the summary spreadsheet in the packages are not mirrored. Source packages: `EMSR712_AOI01_DEL_MONIT01_v2.zip`, `EMSR712_AOI01_DEL_MONIT02_v2.zip`, `EMSR712_AOI01_DEL_MONIT03_v2.zip`, `EMSR712_AOI01_DEL_MONIT04_v2.zip`, `EMSR712_AOI01_DEL_MONIT05_v2.zip`, `EMSR712_AOI01_DEL_MONIT06_v2.zip`, `EMSR712_AOI01_DEL_MONIT07_v3.zip`, `EMSR712_AOI01_DEL_PRODUCT_v2.zip`, `EMSR712_AOI02_DEL_MONIT01_v3.zip`, `EMSR712_AOI02_DEL_MONIT02_v3.zip`, `EMSR712_AOI02_DEL_MONIT03_v2.zip`, `EMSR712_AOI02_DEL_MONIT05_v2.zip`, `EMSR712_AOI02_DEL_MONIT06_v2.zip`, `EMSR712_AOI02_DEL_PRODUCT_v2.zip`, `EMSR712_AOI03_DEL_MONIT01_v2.zip`, `EMSR712_AOI03_DEL_MONIT02_v2.zip`, `EMSR712_AOI03_DEL_MONIT03_v2.zip`, `EMSR712_AOI03_DEL_MONIT04_v2.zip`, `EMSR712_AOI03_DEL_MONIT05_v2.zip`, `EMSR712_AOI03_DEL_MONIT06_v3.zip`, `EMSR712_AOI03_DEL_MONIT07_v2.zip`, `EMSR712_AOI03_DEL_MONIT08_v2.zip`, `EMSR712_AOI03_DEL_PRODUCT_v2.zip`, `EMSR712_AOI04_DEL_MONIT01_v3.zip`, `EMSR712_AOI04_DEL_MONIT02_v3.zip`, `EMSR712_AOI04_DEL_MONIT03_v4.zip`, `EMSR712_AOI04_DEL_MONIT04_v3.zip`, `EMSR712_AOI04_DEL_MONIT05_v2.zip`, `EMSR712_AOI04_DEL_MONIT06_v2.zip`, `EMSR712_AOI04_DEL_PRODUCT_v2.zip`, `EMSR712_AOI05_DEL_MONIT01_v2.zip`, `EMSR712_AOI05_DEL_MONIT02_v2.zip`, `EMSR712_AOI05_DEL_MONIT03_v3.zip`, `EMSR712_AOI05_DEL_MONIT04_v2.zip`, `EMSR712_AOI05_DEL_MONIT05_v2.zip`, `EMSR712_AOI05_DEL_MONIT06_v2.zip`, `EMSR712_AOI05_DEL_MONIT07_v2.zip`, `EMSR712_AOI05_DEL_MONIT08_v2.zip`, `EMSR712_AOI05_DEL_PRODUCT_v2.zip`, `EMSR712_AOI06_DEL_MONIT01_v3.zip`, `EMSR712_AOI06_DEL_MONIT02_v3.zip`, `EMSR712_AOI06_DEL_MONIT03_v3.zip`, `EMSR712_AOI06_DEL_MONIT04_v4.zip`, `EMSR712_AOI06_DEL_MONIT05_v2.zip`, `EMSR712_AOI06_DEL_MONIT06_v2.zip`, `EMSR712_AOI06_DEL_MONIT07_v2.zip`, `EMSR712_AOI06_DEL_PRODUCT_v3.zip`, `EMSR712_AOI07_DEL_MONIT01_v3.zip`, `EMSR712_AOI07_DEL_MONIT02_v3.zip`, `EMSR712_AOI07_DEL_MONIT03_v3.zip`, `EMSR712_AOI07_DEL_MONIT04_v2.zip`, `EMSR712_AOI07_DEL_MONIT05_v3.zip`, `EMSR712_AOI07_DEL_MONIT06_v3.zip`, `EMSR712_AOI07_DEL_PRODUCT_v3.zip`, `EMSR712_AOI08_DEL_MONIT01_v3.zip`, `EMSR712_AOI08_DEL_MONIT02_v2.zip`, `EMSR712_AOI08_DEL_MONIT03_v3.zip`, `EMSR712_AOI08_DEL_MONIT04_v2.zip`, `EMSR712_AOI08_DEL_MONIT05_v2.zip`, `EMSR712_AOI08_DEL_MONIT06_v2.zip`, `EMSR712_AOI08_DEL_MONIT07_v2.zip`, `EMSR712_AOI08_DEL_PRODUCT_v3.zip`, `EMSR712_AOI09_DEL_MONIT01_v2.zip`, `EMSR712_AOI09_DEL_MONIT02_v3.zip`, `EMSR712_AOI09_DEL_MONIT03_v3.zip`, `EMSR712_AOI09_DEL_MONIT04_v3.zip`, `EMSR712_AOI09_DEL_MONIT05_v2.zip`, `EMSR712_AOI09_DEL_PRODUCT_v2.zip`, `EMSR712_AOI10_DEL_MONIT01_v3.zip`, `EMSR712_AOI10_DEL_MONIT03_v2.zip`, `EMSR712_AOI10_DEL_PRODUCT_v2.zip`.

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr712/emsr712-observed-event/collection.json).
