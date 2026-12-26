# emsr851-transportation: agent guide

EMSR851, Flood in  Sri Lanka (Sri Lanka), activated 2025-12-01. AOIs: 01 Colombo, 04 Hakgala, 05 Pulmoddai, 06 Angoda, 07 Malwana, 08 Pugoda, 09 Gampola, 10 Pottuvil, 11 Nainakadu, 13 Danowita, 15 Moragahakanda, 17 Saliyawewa, 18 Mannar, 19 Chemmalai, 20 Kaluwa Vaadi, 21 Mihintale.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR851_AOI01_GRA_MONIT01_v1.zip`, `EMSR851_AOI01_GRA_PRODUCT_v1.zip`, `EMSR851_AOI04_GRA_PRODUCT_v1.zip`, `EMSR851_AOI05_GRA_MONIT01_v1.zip`, `EMSR851_AOI06_GRA_MONIT01_v1.zip`, `EMSR851_AOI06_GRA_MONIT02_v1.zip`, `EMSR851_AOI06_GRA_PRODUCT_v1.zip`, `EMSR851_AOI07_GRA_PRODUCT_v1.zip`, `EMSR851_AOI08_GRA_PRODUCT_v1.zip`, `EMSR851_AOI09_GRA_PRODUCT_v1.zip`, `EMSR851_AOI10_GRA_PRODUCT_v1.zip`, `EMSR851_AOI11_GRA_PRODUCT_v1.zip`, `EMSR851_AOI13_GRA_PRODUCT_v1.zip`, `EMSR851_AOI15_GRA_PRODUCT_v1.zip`, `EMSR851_AOI17_GRA_PRODUCT_v1.zip`, `EMSR851_AOI18_GRA_PRODUCT_v1.zip`, `EMSR851_AOI19_GRA_PRODUCT_v1.zip`, `EMSR851_AOI20_GRA_PRODUCT_v1.zip`, `EMSR851_AOI21_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 20,300
- `product_type`: `GRA` 20,300
- `notation`: `Not Applicable` 20,300
- `det_method`: `Photo-interpretation` 15,319; `Not Applicable` 4,981
- `damage_gra`: `No visible damage` 14,146; `Not Analysed` 4,637; `Possibly damaged` 1,455; `Damaged` 57; `Destroyed` 5
- `obj_type`: `211-Highways, Streets and Roads` 19,984; `212-Railways` 315; `213-Airfield` 1
- `info`: `21122-Local Road` 16,125; `21124-Cart Track` 1,527; `21121-Secondary Road` 851; `2111-Highways` 811; `21120-Primary Road` 666; `2121-Long-distance railways` 315; `997-Not Applicable` 4; `2130-Airfield runways` 1
- `dmg_src_name`: `Pleiades Neo` 7,370; `Not Applicable` 3,832; `Pleiades-1A-1B` 2,651; `WorldView-3` 2,609; `GeoEye-1` 2,452; `GeoEye` 694; `WorldView-2` 582; `Legion` 110
- `or_src_name`: `Open Street Map` 20,267; `WorldView-2` 27; `WorldView-3` 6

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr851/emsr851-transportation/emsr851-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR851](../README.md).
- AOI outlines: `aoi_number` joins [emsr851-analysis-extent](../emsr851-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
