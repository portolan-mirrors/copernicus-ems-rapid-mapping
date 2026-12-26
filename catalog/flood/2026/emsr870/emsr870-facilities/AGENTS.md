# emsr870-facilities: agent guide

EMSR870, Flood in Ecuador (Ecuador), activated 2026-03-11. AOIs: 13 Babahoyo.

Layers `facilitiesL`, `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR870_AOI13_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesL` 10; `facilitiesA` 10
- `product_type`: `GRA` 20
- `notation`: `Not Applicable` 20
- `det_method`: `Photo-interpretation` 20
- `damage_gra`: `Possibly damaged` 14; `Damaged` 6
- `obj_type`: `22-Pipelines, Communication and Electricity Lines` 10; `24-Other Civil Engineering Works` 9; `215-Harbours, waterways, dams and other waterworks` 1
- `info`: `2214-Long-distance electricity lines` 10; `2412-Other sport and recreation constructions` 9; `21512-Settling Basin` 1
- `dmg_src_name`: `Legion` 20
- `or_src_name`: `Open Street Map` 20

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr870/emsr870-facilities/emsr870-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR870](../README.md).
- AOI outlines: `aoi_number` joins [emsr870-analysis-extent](../emsr870-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
