# emsr798-facilities: agent guide

EMSR798, Earthquakes in Myanmar (Myanmar), activated 2025-03-28. AOIs: 12 Sinthay River, 17 Pyawbwe, 25 Dekkhina Thiri, 29 Shein Ma Kar, 31 Wetlet, 32 Moksogyon, 33 Shwebo, 36 Letpanhla, 37 KyiTaukPauk, 38 Shaukpinyoe, 42 Yentha, 46 Shwe Twin Kone, 49 Demoso, 50 HoKho, 51 KyatPyin, 53 Moe Bye, 55 Nawnghkio, 56 Ngan Myar Kyi, 57 Tigyaing.

Layers `facilitiesL`, `facilitiesA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR798_AOI12_GRA_PRODUCT_v2.zip`, `EMSR798_AOI17_GRA_PRODUCT_v1.zip`, `EMSR798_AOI25_GRA_PRODUCT_v2.zip`, `EMSR798_AOI29_REF_PRODUCT_v1.zip`, `EMSR798_AOI31_REF_PRODUCT_v1.zip`, `EMSR798_AOI32_REF_PRODUCT_v1.zip`, `EMSR798_AOI33_REF_PRODUCT_v1.zip`, `EMSR798_AOI36_REF_PRODUCT_v1.zip`, `EMSR798_AOI37_REF_PRODUCT_v2.zip`, `EMSR798_AOI38_REF_PRODUCT_v1.zip`, `EMSR798_AOI42_REF_PRODUCT_v1.zip`, `EMSR798_AOI46_REF_PRODUCT_v1.zip`, `EMSR798_AOI49_REF_PRODUCT_v2.zip`, `EMSR798_AOI50_REF_PRODUCT_v1.zip`, `EMSR798_AOI51_GRA_PRODUCT_v1.zip`, `EMSR798_AOI51_REF_PRODUCT_v1.zip`, `EMSR798_AOI53_REF_PRODUCT_v1.zip`, `EMSR798_AOI55_REF_PRODUCT_v1.zip`, `EMSR798_AOI56_REF_PRODUCT_v1.zip`, `EMSR798_AOI57_REF_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesL` 45; `facilitiesA` 25
- `product_type`: `REF` 64; `GRA` 6
- `notation`: `Not Applicable` 70
- `det_method`: `Not Applicable` 61; `Photo-interpretation` 9
- `damage_gra`: `<null>` 64; `Damaged` 3; `Possibly damaged` 3
- `obj_type`: `22-Pipelines, Communication and Electricity Lines` 44; `24-Other Civil Engineering Works` 19; `215-Harbours, waterways, dams and other waterworks` 6; `23-Complex Constructions on Industrial Sites` 1
- `info`: `2214-Long-distance electricity lines` 43; `2411-Sports grounds` 13; `2152-Dams` 6; `2412-Other sport and recreation constructions` 5; `242-Other civil engineering works not elsewhere classified` 1; `2301-Constructions for mining or extraction` 1; `221-Long-distance pipelines, communication and electricity lines` 1
- `dmg_src_name`: `Not Applicable` 64; `Pleiades-1A-1B` 6
- `or_src_name`: `Open Street Map` 63; `Pleiades Neo` 7

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr798/emsr798-facilities/emsr798-facilities.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR798](../README.md).
- AOI outlines: `aoi_number` joins [emsr798-analysis-extent](../emsr798-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
