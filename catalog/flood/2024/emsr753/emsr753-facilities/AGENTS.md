# emsr753-facilities: agent guide

EMSR753, Flood in Borno, Nigeria (Nigeria), activated 2024-09-10. AOIs: 01 Maiduguri.

Layers `facilitiesL`, `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR753_AOI01_GRA_MONIT01_v1.zip`, `EMSR753_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesL` 2; `facilitiesA` 1
- `product_type`: `GRA` 3
- `notation`: `Not Applicable` 3
- `det_method`: `Photo-interpretation` 3
- `damage_gra`: `Destroyed` 2; `Possibly damaged` 1
- `obj_type`: `215-Harbours, waterways, dams and other waterworks` 2; `24-Other Civil Engineering Works` 1
- `info`: `2152-Dams` 2; `2412-Other sport and recreation constructions` 1
- `dmg_src_name`: `GeoEye-1` 2; `Pleiades-1A-1B` 1
- `or_src_name`: `Open Street Map` 3

`damage_gra` = `Destroyed` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr753/emsr753-facilities/emsr753-facilities.parquet')
WHERE "damage_gra" = 'Destroyed'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR753](../README.md).
- AOI outlines: `aoi_number` joins [emsr753-analysis-extent](../emsr753-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
