# emsr848-analysis-extent: agent guide

EMSR848, Flood in central Viet Nam (Viet Nam), activated 2025-10-30. AOIs: 01 Quang Ngai, 02 Tam Ky, 03 Da Nang, 04 Hue, 05 West Hue, 06 East Hue, 07 Xu Hue, 08 Ap Phù Le, 09 Huong So, 10 Phu Ngan, 11 Quang Thai, 12 Duong No, 13 Thuy Luong, 14 Loc An, 15 Vinh Phu, 16 Quy Nhon, 17 Tuy Hoa, 18 Nha Trang, 19 Kim Chau.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR848_AOI01_DEL_MONIT01_v1.zip`, `EMSR848_AOI01_DEL_MONIT02_v1.zip`, `EMSR848_AOI01_DEL_MONIT03_v1.zip`, `EMSR848_AOI01_DEL_PRODUCT_v1.zip`, `EMSR848_AOI02_DEL_MONIT01_v1.zip`, `EMSR848_AOI02_DEL_MONIT02_v1.zip`, `EMSR848_AOI02_DEL_MONIT03_v1.zip`, `EMSR848_AOI02_DEL_PRODUCT_v1.zip`, `EMSR848_AOI02_GRA_PRODUCT_v1.zip`, `EMSR848_AOI03_DEL_MONIT01_v1.zip`, `EMSR848_AOI03_DEL_MONIT02_v1.zip`, `EMSR848_AOI03_DEL_MONIT03_v1.zip`, `EMSR848_AOI03_DEL_MONIT04_v1.zip`, `EMSR848_AOI03_DEL_PRODUCT_v1.zip`, `EMSR848_AOI03_GRA_PRODUCT_v1.zip`, `EMSR848_AOI04_DEL_MONIT01_v1.zip`, `EMSR848_AOI04_DEL_MONIT02_v1.zip`, `EMSR848_AOI04_DEL_MONIT03_v1.zip`, `EMSR848_AOI04_DEL_PRODUCT_v1.zip`, `EMSR848_AOI05_DEL_PRODUCT_v1.zip`, `EMSR848_AOI05_REF_PRODUCT_v1.zip`, `EMSR848_AOI06_DEL_PRODUCT_v1.zip`, `EMSR848_AOI06_REF_PRODUCT_v1.zip`, `EMSR848_AOI07_DEL_PRODUCT_v1.zip`, `EMSR848_AOI08_GRA_PRODUCT_v1.zip`, `EMSR848_AOI09_GRA_PRODUCT_v1.zip`, `EMSR848_AOI10_GRA_PRODUCT_v1.zip`, `EMSR848_AOI11_GRA_PRODUCT_v1.zip`, `EMSR848_AOI12_GRA_PRODUCT_v1.zip`, `EMSR848_AOI13_GRA_PRODUCT_v1.zip`, `EMSR848_AOI14_GRA_PRODUCT_v1.zip`, `EMSR848_AOI15_GRA_PRODUCT_v1.zip`, `EMSR848_AOI16_DEL_MONIT01_v1.zip`, `EMSR848_AOI16_DEL_PRODUCT_v1.zip`, `EMSR848_AOI17_DEL_MONIT01_v1.zip`, `EMSR848_AOI17_DEL_MONIT02_v1.zip`, `EMSR848_AOI17_DEL_PRODUCT_v1.zip`, `EMSR848_AOI18_DEL_MONIT01_v1.zip`, `EMSR848_AOI18_DEL_PRODUCT_v1.zip`, `EMSR848_AOI19_DEL_MONIT01_v1.zip`, `EMSR848_AOI19_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 1,138; `imageFootprintA` 158; `areaOfInterestA` 41
- `product_type`: `DEL` 1,022; `GRA` 233; `REF` 82
- `obj_type`: `Not Analysed` 1,138; `Image Footprint` 90; `Not Analysed - No data` 68; `<null>` 41
- `or_src_name`: `GeoEye-1` 951; `Legion` 174; `SPOT-6-7` 93; `<null>` 41; `Sentinel-2` 34; `Sentinel-1` 14; `ICEYE` 13; `COSMO-SkyMed` 5; `COSMO-SkyMed Second Generation` 4; `WorldView-2` 3; `ESRI World Imagery` 2; `TerraSAR-X` 2; `PAZ-1` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr848/emsr848-analysis-extent/emsr848-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR848](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR848' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
