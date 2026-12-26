# emsr848-observed-event: agent guide

EMSR848, Flood in central Viet Nam (Viet Nam), activated 2025-10-30. AOIs: 01 Quang Ngai, 02 Tam Ky, 03 Da Nang, 04 Hue, 05 West Hue, 06 East Hue, 07 Xu Hue, 08 Ap Phù Le, 09 Huong So, 10 Phu Ngan, 11 Quang Thai, 12 Duong No, 13 Thuy Luong, 14 Loc An, 15 Vinh Phu, 16 Quy Nhon, 17 Tuy Hoa, 18 Nha Trang, 19 Kim Chau.

Layers `floodDepthA`, `modelledEventA`, `maximumFloodExtentA`, `observedEventA`, `observedEventP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR848_AOI01_DEL_MONIT01_v1.zip`, `EMSR848_AOI01_DEL_MONIT02_v1.zip`, `EMSR848_AOI01_DEL_MONIT03_v1.zip`, `EMSR848_AOI01_DEL_PRODUCT_v1.zip`, `EMSR848_AOI02_DEL_MONIT01_v1.zip`, `EMSR848_AOI02_DEL_MONIT02_v1.zip`, `EMSR848_AOI02_DEL_MONIT03_v1.zip`, `EMSR848_AOI02_DEL_PRODUCT_v1.zip`, `EMSR848_AOI02_GRA_PRODUCT_v1.zip`, `EMSR848_AOI03_DEL_MONIT01_v1.zip`, `EMSR848_AOI03_DEL_MONIT02_v1.zip`, `EMSR848_AOI03_DEL_MONIT03_v1.zip`, `EMSR848_AOI03_DEL_MONIT04_v1.zip`, `EMSR848_AOI03_DEL_PRODUCT_v1.zip`, `EMSR848_AOI03_GRA_PRODUCT_v1.zip`, `EMSR848_AOI04_DEL_MONIT01_v1.zip`, `EMSR848_AOI04_DEL_MONIT02_v1.zip`, `EMSR848_AOI04_DEL_MONIT03_v1.zip`, `EMSR848_AOI04_DEL_PRODUCT_v1.zip`, `EMSR848_AOI05_DEL_PRODUCT_v1.zip`, `EMSR848_AOI06_DEL_PRODUCT_v1.zip`, `EMSR848_AOI07_DEL_PRODUCT_v1.zip`, `EMSR848_AOI08_GRA_PRODUCT_v1.zip`, `EMSR848_AOI09_GRA_PRODUCT_v1.zip`, `EMSR848_AOI10_GRA_PRODUCT_v1.zip`, `EMSR848_AOI11_GRA_PRODUCT_v1.zip`, `EMSR848_AOI12_GRA_PRODUCT_v1.zip`, `EMSR848_AOI13_GRA_PRODUCT_v1.zip`, `EMSR848_AOI14_GRA_PRODUCT_v1.zip`, `EMSR848_AOI15_GRA_PRODUCT_v1.zip`, `EMSR848_AOI16_DEL_MONIT01_v1.zip`, `EMSR848_AOI16_DEL_PRODUCT_v1.zip`, `EMSR848_AOI17_DEL_MONIT01_v1.zip`, `EMSR848_AOI17_DEL_MONIT02_v1.zip`, `EMSR848_AOI17_DEL_PRODUCT_v1.zip`, `EMSR848_AOI18_DEL_MONIT01_v1.zip`, `EMSR848_AOI18_DEL_PRODUCT_v1.zip`, `EMSR848_AOI19_DEL_MONIT01_v1.zip`, `EMSR848_AOI19_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 204,807; `modelledEventA` 72,851; `maximumFloodExtentA` 49,245; `observedEventA` 45,678; `observedEventP` 1
- `product_type`: `DEL` 357,568; `GRA` 15,014
- `event_type`: `<null>` 204,807; `5-Flood` 167,774; `6-Mass Movement` 1
- `obj_desc`: `Estimated Flood Depth` 179,786; `Riverine flood` 157,450; `1` 25,021; `Coastal flood` 6,857; `Flash flood` 3,467; `Mudflow` 1
- `notation`: `<null>` 204,807; `Flooded area` 112,839; `Maximum flood extent` 49,245; `Flood trace` 5,690; `Not Applicable` 1
- `det_method`: `Modelling` 301,882; `Semi-automatic extraction` 45,678; `4` 25,021; `Photo-interpretation` 1
- `dmg_src_name`: `Not Applicable` 326,903; `Sentinel-1` 9,220; `GeoEye-1` 9,043; `ICEYE` 7,910; `Legion` 7,696; `WorldView-2` 5,598; `COSMO-SkyMed` 2,051; `COSMO-SkyMed Second Generation` 1,869; `PAZ-1` 1,513; `TerraSAR-X` 458; `Sentinel-2` 321
- `value`: `<null>` 167,775; `Below 0.50` 89,493; `1.00 to 2.00` 39,015; `0.50 to 1.00` 39,001; `2.00 to 4.00` 27,940; `Above 4.00` 9,358

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr848/emsr848-observed-event/emsr848-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR848](../README.md).
- AOI outlines: `aoi_number` joins [emsr848-analysis-extent](../emsr848-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR848' selects these rows.
