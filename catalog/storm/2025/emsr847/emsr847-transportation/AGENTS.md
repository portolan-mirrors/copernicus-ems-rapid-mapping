# emsr847-transportation: agent guide

EMSR847, Tropical Cyclone Melissa in the Caribbean (Haiti, Cuba, Jamaica), activated 2025-10-26. AOIs: 01 Kingston, 02 Portmore, 03 Morant Bay, 04 Fairy Hills, 13 Santiago de Cuba, 16 Big Woods, 17 Bull Savanna, 18 Montego Bay, 19 Savanna la Mar, 20 Negril, 21 Black River, 23 Bayamo, 24 Holguin, 25 Jiguani, 26 Arlington, 27 Santa Cruz, 28 Top Hill, 29 Bartons, 30 Darliston, 31 Albert Town, 32 St Anns Bay, 33 Gayle, 34 Port Antonio, 35 Mandeville, 36 Orange Bay, 37 Pondside, 38 Belmont, 39 White House.

Layers `transportationL`, `transportationA`, `transportationP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR847_AOI01_REF_PRODUCT_v1.zip`, `EMSR847_AOI02_REF_PRODUCT_v1.zip`, `EMSR847_AOI03_REF_PRODUCT_v1.zip`, `EMSR847_AOI04_REF_PRODUCT_v1.zip`, `EMSR847_AOI13_GRA_MONIT01_v1.zip`, `EMSR847_AOI13_GRA_PRODUCT_v1.zip`, `EMSR847_AOI16_GRA_MONIT01_v1.zip`, `EMSR847_AOI16_GRA_MONIT02_v1.zip`, `EMSR847_AOI16_GRA_PRODUCT_v1.zip`, `EMSR847_AOI17_GRA_MONIT01_v2.zip`, `EMSR847_AOI17_GRA_MONIT02_v1.zip`, `EMSR847_AOI17_GRA_PRODUCT_v1.zip`, `EMSR847_AOI18_GRA_MONIT01_v1.zip`, `EMSR847_AOI18_GRA_PRODUCT_v1.zip`, `EMSR847_AOI19_GRA_MONIT01_v1.zip`, `EMSR847_AOI19_GRA_PRODUCT_v1.zip`, `EMSR847_AOI20_GRA_MONIT01_v2.zip`, `EMSR847_AOI20_GRA_MONIT02_v1.zip`, `EMSR847_AOI20_GRA_PRODUCT_v1.zip`, `EMSR847_AOI21_GRA_PRODUCT_v1.zip`, `EMSR847_AOI23_GRA_PRODUCT_v1.zip`, `EMSR847_AOI24_GRA_MONIT01_v1.zip`, `EMSR847_AOI24_GRA_PRODUCT_v1.zip`, `EMSR847_AOI25_GRA_PRODUCT_v1.zip`, `EMSR847_AOI26_GRA_MONIT01_v1.zip`, `EMSR847_AOI26_GRA_MONIT02_v1.zip`, `EMSR847_AOI26_GRA_PRODUCT_v1.zip`, `EMSR847_AOI27_GRA_MONIT01_v1.zip`, `EMSR847_AOI27_GRA_PRODUCT_v2.zip`, `EMSR847_AOI28_GRA_PRODUCT_v2.zip`, `EMSR847_AOI29_GRA_MONIT01_v1.zip`, `EMSR847_AOI29_GRA_PRODUCT_v1.zip`, `EMSR847_AOI30_GRA_MONIT01_v1.zip`, `EMSR847_AOI30_GRA_PRODUCT_v1.zip`, `EMSR847_AOI31_GRA_MONIT01_v1.zip`, `EMSR847_AOI31_GRA_PRODUCT_v1.zip`, `EMSR847_AOI32_GRA_MONIT01_v1.zip`, `EMSR847_AOI32_GRA_PRODUCT_v1.zip`, `EMSR847_AOI33_GRA_PRODUCT_v1.zip`, `EMSR847_AOI34_GRA_PRODUCT_v1.zip`, `EMSR847_AOI35_GRA_PRODUCT_v1.zip`, `EMSR847_AOI36_GRA_PRODUCT_v1.zip`, `EMSR847_AOI37_GRA_MONIT01_v1.zip`, `EMSR847_AOI37_GRA_PRODUCT_v1.zip`, `EMSR847_AOI38_GRA_PRODUCT_v1.zip`, `EMSR847_AOI39_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 81,148; `transportationA` 11; `transportationP` 9
- `product_type`: `GRA` 65,005; `REF` 16,163
- `notation`: `Not Applicable` 81,034; `500` 134
- `det_method`: `Photo-interpretation` 53,102; `Not Applicable` 28,066
- `damage_gra`: `No visible damage` 51,276; `<null>` 16,163; `Not Analysed` 9,766; `Possibly damaged` 3,354; `Destroyed` 379; `Damaged` 230
- `obj_type`: `211-Highways, Streets and Roads` 80,347; `212-Railways` 722; `213-Airfield` 69; `215-Harbours, waterways, dams and other waterworksÂ ` (ends with U+00A0) 12; `214-Bridges, Elevated Highways, Tunnels and Subways` 9; `215-Harbours, waterways, dams and other waterworks` 9
- `info`: `21122-Local Road` 63,934; `21124-Cart Track` 9,046; `21120-Primary Road` 3,671; `21121-Secondary Road` 2,492; `2111-Highways` 1,199; `2121-Long-distance railways` 722; `2130-Airfield runways` 69; `21510-Harbours` 12; `997-Not Applicable` 10; `2141-Bridges and elevated highways` 9; `21511-Berthing Structure` 4
- `dmg_src_name`: `Not Applicable` 19,619; `Pleiades Neo` 16,630; `Pleiades-1A-1B` 15,663; `WorldView-3` 12,396; `Legion` 8,866; `GeoEye-1` 5,501; `WorldView-2` 2,493
- `or_src_name`: `Open Street Map` 75,458; `WorldView-3` 5,640; `ESRI World Imagery` 23; `Pleiades-1A-1B` 20; `GeoEye-1` 18; `Legion` 8; `Pleiades Neo` 1

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr847/emsr847-transportation/emsr847-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR847](../README.md).
- AOI outlines: `aoi_number` joins [emsr847-analysis-extent](../emsr847-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
