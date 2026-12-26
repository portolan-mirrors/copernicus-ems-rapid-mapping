# emsr780-facilities: agent guide

EMSR780, Tropical Cyclone CHIDO in Mayotte, France (France), activated 2024-12-13. AOIs: 02 Koungou, 03 Kaweni, 04 Mamoudzou, 05 La Vigie, 06 Majicavo-Koropa, 07 Bandrele, 08 Dembeni.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR780_AOI02_GRA_PRODUCT_v1.zip`, `EMSR780_AOI03_GRA_PRODUCT_v1.zip`, `EMSR780_AOI04_GRA_PRODUCT_v1.zip`, `EMSR780_AOI05_GRA_PRODUCT_v1.zip`, `EMSR780_AOI06_GRA_PRODUCT_v1.zip`, `EMSR780_AOI07_GRA_PRODUCT_v1.zip`, `EMSR780_AOI08_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 29
- `product_type`: `GRA` 29
- `notation`: `Not Applicable` 29
- `det_method`: `Photo-interpretation` 29
- `damage_gra`: `Damaged` 15; `Possibly damaged` 13; `Destroyed` 1
- `obj_type`: `24-Other Civil Engineering Works` 26; `23-Complex Constructions on Industrial Sites` 2; `215-Harbours, waterways, dams and other waterworks` 1
- `info`: `2411-Sports grounds` 16; `241-Sport and recreation constructions` 7; `2412-Other sport and recreation constructions` 3; `2301-Constructions for mining or extraction` 2; `21512-Settling Basin` 1
- `dmg_src_name`: `Pleiades-1A-1B` 21; `Pleiades Neo` 8
- `or_src_name`: `Open Street Map` 29

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr780/emsr780-facilities/emsr780-facilities.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR780](../README.md).
- AOI outlines: `aoi_number` joins [emsr780-analysis-extent](../emsr780-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
