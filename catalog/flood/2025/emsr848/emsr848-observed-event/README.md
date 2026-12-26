# EMSR848 Flood in central Viet Nam: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `modelledEventA`, `maximumFloodExtentA`, `observedEventA`, `observedEventP`) of the Copernicus EMS Rapid Mapping activation [EMSR848](https://mapping.emergency.copernicus.eu/activations/EMSR848/), Flood in central Viet Nam (Flood, Viet Nam): 372,582 features from 39 product package(s), AOI 01 Quang Ngai, 02 Tam Ky, 03 Da Nang, 04 Hue, 05 West Hue, 06 East Hue, 07 Xu Hue, 08 Ap Phù Le, 09 Huong So, 10 Phu Ngan, 11 Quang Thai, 12 Duong No, 13 Thuy Luong, 14 Loc An, 15 Vinh Phu, 16 Quy Nhon, 17 Tuy Hoa, 18 Nha Trang, 19 Kim Chau. Rows by `source_layer`: floodDepthA (204,807), modelledEventA (72,851), maximumFloodExtentA (49,245), and 2 more values (45,679 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR848. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR848] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr848-observed-event.parquet` (GeoParquet), `emsr848-observed-event.pmtiles` (tiles, layer `emsr848-observed-event`), `styles/default.json`.

## Columns

25 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `SHAPE_Leng`, `SHAPE_Area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`. EMS publishes no meaning for `SHAPE_Leng`, `SHAPE_Area`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (204,807), `modelledEventA` (72,851), `maximumFloodExtentA` (49,245), `observedEventA` (45,678) |
| `product_type` | `DEL` (357,568), `GRA` (15,014) |
| `event_type` | `<null>` (204,807), `5-Flood` (167,774), `6-Mass Movement` (1) |
| `obj_desc` | `Estimated Flood Depth` (179,786), `Riverine flood` (157,450), `1` (25,021), `Coastal flood` (6,857) |
| `notation` | `<null>` (204,807), `Flooded area` (112,839), `Maximum flood extent` (49,245), `Flood trace` (5,690) |
| `det_method` | `Modelling` (301,882), `Semi-automatic extraction` (45,678), `4` (25,021), `Photo-interpretation` (1) |
| `dmg_src_name` | `Not Applicable` (326,903), `Sentinel-1` (9,220), `GeoEye-1` (9,043), `ICEYE` (7,910) |
| `value` | `<null>` (167,775), `Below 0.50` (89,493), `1.00 to 2.00` (39,015), `0.50 to 1.00` (39,001) |

## Provenance

From the EMS Rapid Mapping API record of EMSR848 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR848_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR848_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR848_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR848_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR848_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR848_AOI02_DEL_MONIT02_v1.zip`: AOI 02, Delineation, monitoring 2, version 1
- `EMSR848_AOI02_DEL_MONIT03_v1.zip`: AOI 02, Delineation, monitoring 3, version 1
- `EMSR848_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR848_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR848_AOI03_DEL_MONIT01_v1.zip`: AOI 03, Delineation, monitoring 1, version 1
- `EMSR848_AOI03_DEL_MONIT02_v1.zip`: AOI 03, Delineation, monitoring 2, version 1
- `EMSR848_AOI03_DEL_MONIT03_v1.zip`: AOI 03, Delineation, monitoring 3, version 1
- `EMSR848_AOI03_DEL_MONIT04_v1.zip`: AOI 03, Delineation, monitoring 4, version 1
- `EMSR848_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1
- `EMSR848_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR848_AOI04_DEL_MONIT01_v1.zip`: AOI 04, Delineation, monitoring 1, version 1
- `EMSR848_AOI04_DEL_MONIT02_v1.zip`: AOI 04, Delineation, monitoring 2, version 1
- `EMSR848_AOI04_DEL_MONIT03_v1.zip`: AOI 04, Delineation, monitoring 3, version 1
- `EMSR848_AOI04_DEL_PRODUCT_v1.zip`: AOI 04, Delineation, first product, version 1
- `EMSR848_AOI05_DEL_PRODUCT_v1.zip`: AOI 05, Delineation, first product, version 1
- `EMSR848_AOI06_DEL_PRODUCT_v1.zip`: AOI 06, Delineation, first product, version 1
- `EMSR848_AOI07_DEL_PRODUCT_v1.zip`: AOI 07, Delineation, first product, version 1
- `EMSR848_AOI08_GRA_PRODUCT_v1.zip`: AOI 08, Grading, first product, version 1
- `EMSR848_AOI09_GRA_PRODUCT_v1.zip`: AOI 09, Grading, first product, version 1
- `EMSR848_AOI10_GRA_PRODUCT_v1.zip`: AOI 10, Grading, first product, version 1
- `EMSR848_AOI11_GRA_PRODUCT_v1.zip`: AOI 11, Grading, first product, version 1
- `EMSR848_AOI12_GRA_PRODUCT_v1.zip`: AOI 12, Grading, first product, version 1
- `EMSR848_AOI13_GRA_PRODUCT_v1.zip`: AOI 13, Grading, first product, version 1
- `EMSR848_AOI14_GRA_PRODUCT_v1.zip`: AOI 14, Grading, first product, version 1
- `EMSR848_AOI15_GRA_PRODUCT_v1.zip`: AOI 15, Grading, first product, version 1
- `EMSR848_AOI16_DEL_MONIT01_v1.zip`: AOI 16, Delineation, monitoring 1, version 1
- `EMSR848_AOI16_DEL_PRODUCT_v1.zip`: AOI 16, Delineation, first product, version 1
- `EMSR848_AOI17_DEL_MONIT01_v1.zip`: AOI 17, Delineation, monitoring 1, version 1
- `EMSR848_AOI17_DEL_MONIT02_v1.zip`: AOI 17, Delineation, monitoring 2, version 1
- `EMSR848_AOI17_DEL_PRODUCT_v1.zip`: AOI 17, Delineation, first product, version 1
- `EMSR848_AOI18_DEL_MONIT01_v1.zip`: AOI 18, Delineation, monitoring 1, version 1
- `EMSR848_AOI18_DEL_PRODUCT_v1.zip`: AOI 18, Delineation, first product, version 1
- `EMSR848_AOI19_DEL_MONIT01_v1.zip`: AOI 19, Delineation, monitoring 1, version 1
- `EMSR848_AOI19_DEL_PRODUCT_v1.zip`: AOI 19, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr848/emsr848-observed-event/collection.json).
