# emsr930-facilities: agent guide

EMSR930, Storm in Basilicata, Italy. (Italy), activated 2026-09-07. AOIs: 01 Policoro.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR930_AOI01_GRA_MONIT01_v1.zip`, `EMSR930_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 5
- `product_type`: `GRA` 5
- `notation`: `Not Applicable` 5
- `det_method`: `Photo-interpretation` 5
- `damage_gra`: `Possibly damaged` 3; `Damaged` 2
- `obj_type`: `24-Other Civil Engineering Works` 5
- `info`: `241-Sport and recreation constructions` 5
- `dmg_src_name`: `WorldView-3` 3; `Legion` 2
- `or_src_name`: `Pleiades-1A-1B` 5

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr930/emsr930-facilities/emsr930-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR930](../README.md).
- AOI outlines: `aoi_number` joins [emsr930-analysis-extent](../emsr930-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
