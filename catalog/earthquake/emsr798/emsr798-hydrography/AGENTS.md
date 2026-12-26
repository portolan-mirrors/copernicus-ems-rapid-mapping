# emsr798-hydrography: agent guide

EMSR798, Earthquakes in Myanmar (Myanmar), activated 2025-03-28. AOIs: 29 Shein Ma Kar, 30 U Dein, 31 Wetlet, 32 Moksogyon, 33 Shwebo, 34 Singu, 35 Minnywar, 36 Letpanhla, 37 KyiTaukPauk, 38 Shaukpinyoe, 39 Doepinkone, 40 Nyaung Woon, 41 Hton Gyi, 42 Yentha, 43 Thaeinn, 44 NatGyiSin, 45 Saing Pyin Gyi, 46 Shwe Twin Kone, 47 Thabeikkyin, 49 Demoso, 50 HoKho, 51 KyatPyin, 52 Mabein, 53 Moe Bye, 54 Monglon, 55 Nawnghkio, 56 Ngan Myar Kyi, 57 Tigyaing.

Layers `hydrographyA`, `hydrographyL` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR798_AOI29_REF_PRODUCT_v1.zip`, `EMSR798_AOI30_REF_PRODUCT_v2.zip`, `EMSR798_AOI31_REF_PRODUCT_v1.zip`, `EMSR798_AOI32_REF_PRODUCT_v1.zip`, `EMSR798_AOI33_REF_PRODUCT_v1.zip`, `EMSR798_AOI34_REF_PRODUCT_v1.zip`, `EMSR798_AOI35_REF_PRODUCT_v1.zip`, `EMSR798_AOI36_REF_PRODUCT_v1.zip`, `EMSR798_AOI37_REF_PRODUCT_v2.zip`, `EMSR798_AOI38_REF_PRODUCT_v1.zip`, `EMSR798_AOI39_REF_PRODUCT_v1.zip`, `EMSR798_AOI40_REF_PRODUCT_v1.zip`, `EMSR798_AOI41_REF_PRODUCT_v1.zip`, `EMSR798_AOI42_REF_PRODUCT_v1.zip`, `EMSR798_AOI43_REF_PRODUCT_v1.zip`, `EMSR798_AOI44_REF_PRODUCT_v2.zip`, `EMSR798_AOI45_REF_PRODUCT_v1.zip`, `EMSR798_AOI46_REF_PRODUCT_v1.zip`, `EMSR798_AOI47_REF_PRODUCT_v1.zip`, `EMSR798_AOI49_REF_PRODUCT_v2.zip`, `EMSR798_AOI50_REF_PRODUCT_v1.zip`, `EMSR798_AOI51_REF_PRODUCT_v1.zip`, `EMSR798_AOI52_REF_PRODUCT_v2.zip`, `EMSR798_AOI53_REF_PRODUCT_v1.zip`, `EMSR798_AOI54_REF_PRODUCT_v1.zip`, `EMSR798_AOI55_REF_PRODUCT_v1.zip`, `EMSR798_AOI56_REF_PRODUCT_v1.zip`, `EMSR798_AOI57_REF_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `hydrographyA` 1,400; `hydrographyL` 356
- `product_type`: `REF` 1,756
- `notation`: `Not Applicable` 1,756
- `obj_type`: `BH080-Lake` 956; `BH130-Reservoir` 319; `BH141-Stream` 248; `BH140-River` 233
- `or_src_name`: `Pleiades Neo` 916; `WorldView-2` 472; `Pleiades-1A-1B` 213; `Open Street Map` 125; `SPOT-6-7` 21; `PlanetScope` 9

`source_layer` = `hydrographyA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr798/emsr798-hydrography/emsr798-hydrography.parquet')
WHERE "source_layer" = 'hydrographyA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR798](../README.md).
- AOI outlines: `aoi_number` joins [emsr798-analysis-extent](../emsr798-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
