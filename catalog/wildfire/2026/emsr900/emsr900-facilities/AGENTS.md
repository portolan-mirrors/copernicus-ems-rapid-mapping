# emsr900-facilities: agent guide

EMSR900, Wildfire in Central Spain (Spain), activated 2026-07-23. AOIs: 02 Villa del Prado, 04 Piedralaves, 05 San Martin de Valdeiglesias, 06 Navas del Rey, 07 La Rinconada.

Layers `facilitiesL`, `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR900_AOI02_GRA_PRODUCT_v1.zip`, `EMSR900_AOI04_GRA_PRODUCT_v1.zip`, `EMSR900_AOI05_GRA_MONIT01_v1.zip`, `EMSR900_AOI06_GRA_PRODUCT_v1.zip`, `EMSR900_AOI07_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesL` 33; `facilitiesA` 10
- `product_type`: `GRA` 43
- `notation`: `Not Applicable` 43
- `det_method`: `Photo-interpretation` 43
- `damage_gra`: `Possibly damaged` 43
- `obj_type`: `22-Pipelines, Communication and Electricity Lines` 32; `215-Harbours, waterways, dams and other waterworks` 7; `24-Other Civil Engineering Works` 2; `23-Complex Constructions on Industrial Sites` 2
- `info`: `2214-Long-distance electricity lines` 19; `221-Long-distance pipelines, communication and electricity lines` 10; `21512-Settling Basin` 4; `2224-Local electricity and telecommunication cables` 3; `2152-Dams` 3; `2412-Other sport and recreation constructions` 1; `2411-Sports grounds` 1; `2301-Constructions for mining or extraction` 1; `23027-Power Substation` 1
- `dmg_src_name`: `Legion` 32; `Pleiades-1A-1B` 11
- `or_src_name`: `Open Street Map` 43

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr900/emsr900-facilities/emsr900-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR900](../README.md).
- AOI outlines: `aoi_number` joins [emsr900-analysis-extent](../emsr900-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
