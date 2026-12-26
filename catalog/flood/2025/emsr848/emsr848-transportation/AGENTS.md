# emsr848-transportation: agent guide

EMSR848, Flood in central Viet Nam (Viet Nam), activated 2025-10-30. AOIs: 02 Tam Ky, 03 Da Nang, 05 West Hue, 06 East Hue, 08 Ap Phù Le, 09 Huong So, 10 Phu Ngan, 11 Quang Thai, 12 Duong No, 13 Thuy Luong, 14 Loc An, 15 Vinh Phu.

Layers `transportationL`, `transportationP`, `transportationA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR848_AOI02_GRA_PRODUCT_v1.zip`, `EMSR848_AOI03_GRA_PRODUCT_v1.zip`, `EMSR848_AOI05_REF_PRODUCT_v1.zip`, `EMSR848_AOI06_REF_PRODUCT_v1.zip`, `EMSR848_AOI08_GRA_PRODUCT_v1.zip`, `EMSR848_AOI09_GRA_PRODUCT_v1.zip`, `EMSR848_AOI10_GRA_PRODUCT_v1.zip`, `EMSR848_AOI11_GRA_PRODUCT_v1.zip`, `EMSR848_AOI12_GRA_PRODUCT_v1.zip`, `EMSR848_AOI13_GRA_PRODUCT_v1.zip`, `EMSR848_AOI14_GRA_PRODUCT_v1.zip`, `EMSR848_AOI15_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 39,704; `transportationP` 8; `transportationA` 1
- `product_type`: `REF` 22,691; `GRA` 17,022
- `notation`: `Not Applicable` 39,713
- `det_method`: `Not Applicable` 27,078; `Photo-interpretation` 12,635
- `damage_gra`: `<null>` 22,691; `No visible damage` 9,972; `Not Analysed` 4,523; `Possibly damaged` 1,934; `Damaged` 566; `Destroyed` 27
- `obj_type`: `211-Highways, Streets and Roads` 39,581; `212-Railways` 103; `213-Airfield` 21; `214-Bridges, Elevated Highways, Tunnels and Subways` 8
- `info`: `21122-Local Road` 33,610; `21124-Cart Track` 4,347; `2111-Highways` 593; `21121-Secondary Road` 519; `21120-Primary Road` 506; `2121-Long-distance railways` 103; `2130-Airfield runways` 21; `2141-Bridges and elevated highways` 8; `997-Not Applicable` 6
- `dmg_src_name`: `Not Applicable` 24,119; `Legion` 10,859; `GeoEye-1` 2,717; `WorldView-2` 2,018
- `or_src_name`: `Open Street Map` 39,699; `Legion` 12; `SPOT-6-7` 2

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr848/emsr848-transportation/emsr848-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR848](../README.md).
- AOI outlines: `aoi_number` joins [emsr848-analysis-extent](../emsr848-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
