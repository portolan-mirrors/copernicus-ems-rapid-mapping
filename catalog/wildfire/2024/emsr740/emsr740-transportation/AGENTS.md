# emsr740-transportation: agent guide

EMSR740, Wildfire in the Slavyanka Mountain, Bulgaria and Greece (Bulgaria), activated 2024-07-24. AOIs: 02 Karpelevo.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR740_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 2
- `product_type`: `GRA` 2
- `notation`: `Not Applicable` 2
- `det_method`: `Photo-interpretation` 2
- `damage_gra`: `Possibly damaged` 2
- `obj_type`: `211-Highways, Streets and Roads` 2
- `info`: `21124-Cart Track` 2
- `dmg_src_name`: `Pleiades-1A-1B` 2
- `or_src_name`: `Open Street Map` 2

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr740/emsr740-transportation/emsr740-transportation.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR740](../README.md).
- AOI outlines: `aoi_number` joins [emsr740-analysis-extent](../emsr740-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
