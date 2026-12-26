# emsr790-facilities: agent guide

EMSR790, Storm in La Reunion, France (France), activated 2025-02-27. AOIs: 03 Saint Benoit.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR790_AOI03_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 3
- `product_type`: `GRA` 3
- `notation`: `Not Applicable` 3
- `det_method`: `Photo-interpretation` 3
- `damage_gra`: `Damaged` 3
- `obj_type`: `24-Other Civil Engineering Works` 2; `215-Harbours, waterways, dams and other waterworks` 1
- `info`: `2412-Other sport and recreation constructions` 2; `21512-Settling Basin` 1
- `dmg_src_name`: `WorldView-3` 3
- `or_src_name`: `Open Street Map` 3

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr790/emsr790-facilities/emsr790-facilities.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR790](../README.md).
- AOI outlines: `aoi_number` joins [emsr790-analysis-extent](../emsr790-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
