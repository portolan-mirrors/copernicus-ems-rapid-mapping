# emsr902-facilities: agent guide

EMSR902, Wildfire in Biscarrosse, France (France), activated 2026-07-24. AOIs: 01 Biscarrosse.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR902_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 1
- `product_type`: `GRA` 1
- `notation`: `Not Applicable` 1
- `det_method`: `Photo-interpretation` 1
- `damage_gra`: `Damaged` 1
- `obj_type`: `24-Other Civil Engineering Works` 1
- `info`: `2412-Other sport and recreation constructions` 1
- `dmg_src_name`: `Legion` 1
- `or_src_name`: `Open Street Map` 1

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr902/emsr902-facilities/emsr902-facilities.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR902](../README.md).
- AOI outlines: `aoi_number` joins [emsr902-analysis-extent](../emsr902-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
