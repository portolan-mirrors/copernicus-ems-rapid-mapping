# emsr853-facilities: agent guide

EMSR853, Flood in  Bolivia (Bolivia), activated 2025-12-16. AOIs: 04 El Torno, 06 Montero.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR853_AOI04_GRA_MONIT01_v1.zip`, `EMSR853_AOI06_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 3
- `product_type`: `GRA` 3
- `notation`: `Not Applicable` 3
- `det_method`: `Photo-interpretation` 3
- `damage_gra`: `Possibly damaged` 3
- `obj_type`: `24-Other Civil Engineering Works` 3
- `info`: `2412-Other sport and recreation constructions` 2; `241-Sport and recreation constructions` 1
- `dmg_src_name`: `WorldView-3` 2; `Legion` 1
- `or_src_name`: `Open Street Map` 3

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr853/emsr853-facilities/emsr853-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR853](../README.md).
- AOI outlines: `aoi_number` joins [emsr853-analysis-extent](../emsr853-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
