# emsr671-facilities: agent guide

EMSR671, Wildfire in La Palma, Spain (Spain), activated 2023-07-15. AOIs: 01 Puntagorda.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR671_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 1
- `product_type`: `GRA` 1
- `notation`: `Not Applicable` 1
- `det_method`: `Photo-interpretation` 1
- `damage_gra`: `Possibly damaged` 1
- `obj_type`: `24-Other Civil Engineering Works` 1
- `info`: `2412-Other sport and recreation constructions` 1
- `dmg_src_name`: `Pleiades-1A-1B` 1
- `or_src_name`: `Open Street Map` 1

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr671/emsr671-facilities/emsr671-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR671](../README.md).
- AOI outlines: `aoi_number` joins [emsr671-analysis-extent](../emsr671-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
