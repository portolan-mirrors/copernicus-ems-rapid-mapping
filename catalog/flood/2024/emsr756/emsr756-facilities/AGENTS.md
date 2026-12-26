# emsr756-facilities: agent guide

EMSR756, Flood in South West Poland (Poland, Czechia), activated 2024-09-13. AOIs: 13 Klodzko, 16 Nysa city, 17 Kamieniec Zabkowicki, 19 Stronie Slaskie, 20 Glucholazy.

Layers `facilitiesA`, `facilitiesL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR756_AOI13_GRA_PRODUCT_v1.zip`, `EMSR756_AOI16_GRA_PRODUCT_v1.zip`, `EMSR756_AOI17_GRA_PRODUCT_v1.zip`, `EMSR756_AOI19_GRA_MONIT01_v1.zip`, `EMSR756_AOI19_GRA_PRODUCT_v1.zip`, `EMSR756_AOI20_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 31; `facilitiesL` 11
- `product_type`: `GRA` 42
- `notation`: `Not Applicable` 42
- `det_method`: `Photo-interpretation` 33; `Not Applicable` 9
- `damage_gra`: `Possibly damaged` 31; `Destroyed` 7; `Damaged` 4
- `obj_type`: `24-Other Civil Engineering Works` 28; `215-Harbours, waterways, dams and other waterworks` 7; `22-Pipelines, Communication and Electricity Lines` 7
- `info`: `2411-Sports grounds` 16; `2412-Other sport and recreation constructions` 10; `2152-Dams` 6; `2224-Local electricity and telecommunication cables` 6; `241-Sport and recreation constructions` 2; `2214-Long-distance electricity lines` 1; `21512-Settling Basin` 1
- `dmg_src_name`: `GeoEye-1` 24; `WorldView-3` 18
- `or_src_name`: `Open Street Map` 40; `ESRI World Imagery` 1; `PlanetScope` 1

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr756/emsr756-facilities/emsr756-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR756](../README.md).
- AOI outlines: `aoi_number` joins [emsr756-analysis-extent](../emsr756-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
