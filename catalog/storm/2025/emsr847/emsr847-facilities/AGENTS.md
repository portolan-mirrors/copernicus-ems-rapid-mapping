# emsr847-facilities: agent guide

EMSR847, Tropical Cyclone Melissa in the Caribbean (Haiti, Cuba, Jamaica), activated 2025-10-26. AOIs: 01 Kingston, 02 Portmore, 03 Morant Bay, 04 Fairy Hills, 13 Santiago de Cuba, 16 Big Woods, 19 Savanna la Mar, 21 Black River, 25 Jiguani, 32 St Anns Bay, 39 White House.

Layers `facilitiesA`, `facilitiesL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR847_AOI01_REF_PRODUCT_v1.zip`, `EMSR847_AOI02_REF_PRODUCT_v1.zip`, `EMSR847_AOI03_REF_PRODUCT_v1.zip`, `EMSR847_AOI04_REF_PRODUCT_v1.zip`, `EMSR847_AOI13_GRA_MONIT01_v1.zip`, `EMSR847_AOI13_GRA_PRODUCT_v1.zip`, `EMSR847_AOI16_GRA_MONIT01_v1.zip`, `EMSR847_AOI16_GRA_MONIT02_v1.zip`, `EMSR847_AOI16_GRA_PRODUCT_v1.zip`, `EMSR847_AOI19_GRA_MONIT01_v1.zip`, `EMSR847_AOI19_GRA_PRODUCT_v1.zip`, `EMSR847_AOI21_GRA_PRODUCT_v1.zip`, `EMSR847_AOI25_GRA_PRODUCT_v1.zip`, `EMSR847_AOI32_GRA_MONIT01_v1.zip`, `EMSR847_AOI32_GRA_PRODUCT_v1.zip`, `EMSR847_AOI39_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 283; `facilitiesL` 35
- `product_type`: `REF` 261; `GRA` 57
- `notation`: `Not Applicable` 318
- `det_method`: `Not Applicable` 265; `Photo-interpretation` 53
- `damage_gra`: `<null>` 261; `Possibly damaged` 26; `Damaged` 17; `Destroyed` 14
- `obj_type`: `24-Other Civil Engineering Works` 225; `215-Harbours, waterways, dams and other waterworks` 46; `23-Complex Constructions on Industrial Sites` 28; `22-Pipelines, Communication and Electricity Lines` 19
- `info`: `2412-Other sport and recreation constructions` 120; `2411-Sports grounds` 86; `21513-Breakwater` 32; `241-Sport and recreation constructions` 15; `2301-Constructions for mining or extraction` 13; `2302-Power plant constructions` 12; `21512-Settling Basin` 12; `2214-Long-distance electricity lines` 11; `221-Long-distance pipelines, communication and electricity lines` 6; `2420-Dump site` 3; `2304-Heavy industrial plants, not elsewhere classified` 3; `2152-Dams` 2; `2224-Local electricity and telecommunication cables` 2; `242-Other civil engineering works not elsewhere classified` 1
- `dmg_src_name`: `Not Applicable` 261; `Legion` 27; `WorldView-3` 12; `Pleiades Neo` 9; `GeoEye-1` 7; `WorldView-2` 2
- `or_src_name`: `Open Street Map` 291; `ESRI World Imagery` 24; `WorldView-3` 3

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr847/emsr847-facilities/emsr847-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR847](../README.md).
- AOI outlines: `aoi_number` joins [emsr847-analysis-extent](../emsr847-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
