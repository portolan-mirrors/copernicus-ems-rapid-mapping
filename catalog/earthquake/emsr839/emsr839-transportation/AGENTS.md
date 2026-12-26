# emsr839-transportation: agent guide

EMSR839, Earthquake in Afghanistan (Afghanistan), activated 2025-09-01. AOIs: 01 Dona'i, 02 Babur, 05 Kuz Kunar, 06 Nakamora Park, 07 Bamba Kot, 08 Daruntah Dam, 09 Garangal, 10 Asadabad, 11 Chapa Dara, 12 Surdan park.

Layers `transportationL`, `transportationP` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR839_AOI01_REF_PRODUCT_v1.zip`, `EMSR839_AOI02_REF_PRODUCT_v1.zip`, `EMSR839_AOI05_GRA_PRODUCT_v2.zip`, `EMSR839_AOI05_REF_PRODUCT_v1.zip`, `EMSR839_AOI06_REF_PRODUCT_v1.zip`, `EMSR839_AOI07_GRA_MONIT01_v2.zip`, `EMSR839_AOI07_REF_PRODUCT_v1.zip`, `EMSR839_AOI08_REF_PRODUCT_v1.zip`, `EMSR839_AOI09_GRA_PRODUCT_v1.zip`, `EMSR839_AOI09_REF_PRODUCT_v1.zip`, `EMSR839_AOI10_GRA_MONIT01_v1.zip`, `EMSR839_AOI10_GRA_PRODUCT_v1.zip`, `EMSR839_AOI10_REF_PRODUCT_v2.zip`, `EMSR839_AOI11_GRA_PRODUCT_v1.zip`, `EMSR839_AOI11_REF_PRODUCT_v2.zip`, `EMSR839_AOI12_GRA_PRODUCT_v2.zip`, `EMSR839_AOI12_REF_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 2,887; `transportationP` 63
- `product_type`: `REF` 2,067; `GRA` 883
- `notation`: `Not Applicable` 2,950
- `det_method`: `Not Applicable` 1,991; `Photo-interpretation` 959
- `damage_gra`: `<null>` 2,067; `No visible damage` 440; `Not Analysed` 432; `Damaged` 7; `Destroyed` 2; `Possibly damaged` 2
- `obj_type`: `211-Highways, Streets and Roads` 2,887; `214-Bridges, Elevated Highways, Tunnels and Subways` 63
- `info`: `21122-Local Road` 2,198; `21124-Cart Track` 520; `21121-Secondary Road` 98; `2141-Bridges and elevated highways` 63; `21120-Primary Road` 57; `2111-Highways` 11; `997-Not Applicable` 3
- `dmg_src_name`: `Not Applicable` 2,277; `Legion` 500; `WorldView-2` 81; `WorldView-3` 58; `Pleiades Neo` 34
- `or_src_name`: `Open Street Map` 1,364; `ESRI World Imagery` 629; `WorldView-2` 418; `Legion` 287; `WorldView-3` 252

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr839/emsr839-transportation/emsr839-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR839](../README.md).
- AOI outlines: `aoi_number` joins [emsr839-analysis-extent](../emsr839-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
