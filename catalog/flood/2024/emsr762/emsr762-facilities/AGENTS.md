# emsr762-facilities: agent guide

EMSR762, Flood in Emilia-Romagna, Italy (Italy), activated 2024-09-18. AOIs: 04 Molinella, 06 Bagnacavallo.

Layers `facilitiesA`, `facilitiesL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR762_AOI04_GRA_MONIT01_v1.zip`, `EMSR762_AOI04_GRA_PRODUCT_v1.zip`, `EMSR762_AOI06_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 9; `facilitiesL` 2
- `product_type`: `GRA` 11
- `notation`: `Not Applicable` 11
- `det_method`: `Photo-interpretation` 9; `Not Applicable` 2
- `damage_gra`: `Possibly damaged` 7; `Damaged` 2; `Destroyed` 2
- `obj_type`: `24-Other Civil Engineering Works` 4; `23-Complex Constructions on Industrial Sites` 4; `22-Pipelines, Communication and Electricity Lines` 2; `215-Harbours, waterways, dams and other waterworks` 1
- `info`: `2302-Power plant constructions` 3; `2214-Long-distance electricity lines` 2; `2412-Other sport and recreation constructions` 2; `2411-Sports grounds` 2; `21512-Settling Basin` 1; `2301-Constructions for mining or extraction` 1
- `dmg_src_name`: `Drone Imagery` 8; `GeoEye-1` 3
- `or_src_name`: `Open Street Map` 9; `PlanetScope` 1; `CLC` 1

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr762/emsr762-facilities/emsr762-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR762](../README.md).
- AOI outlines: `aoi_number` joins [emsr762-analysis-extent](../emsr762-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
