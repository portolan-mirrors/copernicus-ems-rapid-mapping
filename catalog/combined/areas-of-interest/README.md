# Copernicus EMS Rapid Mapping: all areas of interest (the extent of each map set)

All areas of interest (the extent of each map set) of the public Copernicus EMS Rapid Mapping activations ([EMS portal](https://mapping.emergency.copernicus.eu/activations/)) in one GeoParquet file: only the `areaOfInterestA` rows of every activation collection of the analysis extent (AOI, image footprints, not analysed) family (the other layers of the family, such as image footprints and not-analysed areas, are in the per-activation collections), with the activation's category, countries, name and times on each row. Use it to query across activations, for example the areas mapped in one country and year. The `activation` column links each row to its activation subcatalog. Credit: Copernicus Emergency Management Service (© European Union, 2012-2026). Read [AGENTS.md](AGENTS.md).

## License

> Under Copernicus and Commission Delegated Regulations [ Regulation (EU) No 377/2014 and Commission Delegated Regulation (EU) No 1159/2013 ] the information produced by the Copernicus Emergency Management Service shall be made available to the public on a full, open and free-of-charge basis. However, under exceptional circumstances, dissemination restrictions may be imposed for security reasons or for the protection of third party rights.

Source: the Copernicus EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/), which also say: "Whenever anyone communicates to the public or distributes Copernicus EMS information and/or data such as maps or geospatial data they are required to inform the recipients about the source of that information and/or data by using the following reference". See [Regulation (EU) No 377/2014](https://eur-lex.europa.eu/eli/reg/2014/377/oj) and [Delegated Regulation (EU) No 1159/2013](https://eur-lex.europa.eu/eli/reg_del/2013/1159/oj).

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
| `category` | large_string | Hazard category of the activation, from the API (`category`), for example `Flood`. |
| `subcategory` | large_string | Hazard subcategory of the activation, from the API (`subCategory`). |
| `countries` | list<element: string> | Countries of the activation, from the API (`countries`), as a list. |
| `activation_name` | large_string | Name of the activation, from the API (`name`). |
| `event_time` | timestamp[ns, tz=UTC] | Time of the event, UTC, from the API (`eventTime`). |
| `activation_time` | timestamp[ns, tz=UTC] | Time of the activation, UTC, from the API (`activationTime`). |
| `activation_year` | int64 | Year of `activation_time`. For Flood, Wildfire and Storm it is also the year directory of the activation in this catalog. |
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
| `AREA_KM2` | large_string | No meaning published by EMS; see the manual. |
| `area` | double | "Area Affected by the Event", "area expressed in hectare" (manual 4.3.1). A few packages store it as text with a decimal comma; the mirror reads those as numbers. |
| `or_src_charter_id` | large_string | Added by this mirror from the package's `source` table, joined on `or_src_id`: the International Charter activation id (`charter_id`) of the data source used to extract the reference (pre-event) spatial information. |
| `geometry` | binary | Feature geometry, EPSG:4326 (WGS 84 longitude and latitude), as delivered. |
| `bbox` | struct<xmin: double, ymin: double, xmax: double, ymax: double> | Bounding box of the geometry (GeoParquet 1.1 covering column), added by this mirror. |

## Provenance

Built by `tools/combine.py` from the GeoParquet of every activation collection of the family (see each collection's processing notes), with the activation fields of the API added; the row count must equal the sum of its inputs. Column names that differ only by case between packages (`Shape_Area` and `SHAPE_Area`) are one column. PMTiles by tippecanoe. The backend answered an error for these packages, so their rows are missing (see `manifest/skipped.json`): `EMSR680_AOI08_DEL_PRODUCT_v1.zip`, `EMSR683_AOI09_DEL_MONIT01_v2.zip`, `EMSR914_AOI01_GRA_PRODUCT_v2.zip`. The API gives an event time more than a year before the activation for EMSR661 (2003-05-14); the temporal extent uses the activation time for them, and their `event_time` values are kept as delivered.

Query recipes: [AGENTS.md](AGENTS.md).
