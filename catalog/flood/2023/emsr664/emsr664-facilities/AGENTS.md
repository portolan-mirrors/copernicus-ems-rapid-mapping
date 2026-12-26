# emsr664-facilities: agent guide

EMSR664, Flood in Italy (Italy), activated 2023-05-16. AOIs: 01 Forlì, 02 Lugo, 03 Castel Bolognese, 04 Faenza, 05 Cesena, 06 Budrio, 07 Ravenna.

Layers `facilitiesL`, `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR664_AOI01_GRA_PRODUCT_v2.zip`, `EMSR664_AOI02_GRA_PRODUCT_v1.zip`, `EMSR664_AOI03_GRA_PRODUCT_v1.zip`, `EMSR664_AOI04_GRA_PRODUCT_v1.zip`, `EMSR664_AOI05_GRA_PRODUCT_v2.zip`, `EMSR664_AOI06_GRA_PRODUCT_v1.zip`, `EMSR664_AOI07_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `facilitiesL` 300; `facilitiesA` 115
- `product_type`: `GRA` 415
- `notation`: `Not Applicable` 415
- `det_method`: `Photo-interpretation` 415
- `damage_gra`: `Possibly damaged` 369; `Damaged` 46
- `obj_type`: `22-Pipelines, Communication and Electricity Lines` 300; `24-Other Civil Engineering Works` 88; `23-Complex Constructions on Industrial Sites` 22; `215-Harbours, waterways, dams and other waterworks` 5
- `info`: `2214-Long-distance electricity lines` 299; `2412-Other sport and recreation constructions` 71; `2411-Sports grounds` 16; `2302-Power plant constructions` 12; `2301-Constructions for mining or extraction` 10; `21512-Settling Basin` 5; `2420-Dump site` 1; `2224-Local electricity and telecommunication cables` 1
- `dmg_src_name`: `Pleiades-1A-1B` 352; `SPOT-6-7` 52; `Pleiades Neo` 8; `WorldView-2` 3
- `or_src_name`: `Open Street Map` 406; `Pleiades-1A-1B` 9

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr664/emsr664-facilities/emsr664-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR664](../README.md).
- AOI outlines: `aoi_number` joins [emsr664-analysis-extent](../emsr664-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
