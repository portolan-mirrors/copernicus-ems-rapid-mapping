# emsr789-facilities: agent guide

EMSR789, Flood in Ecuador (Ecuador), activated 2025-02-26. AOIs: 06 Pinas.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR789_AOI06_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 5
- `product_type`: `GRA` 5
- `notation`: `Not Applicable` 5
- `det_method`: `Photo-interpretation` 5
- `damage_gra`: `Possibly damaged` 5
- `obj_type`: `23-Complex Constructions on Industrial Sites` 4; `24-Other Civil Engineering Works` 1
- `info`: `2301-Constructions for mining or extraction` 4; `2412-Other sport and recreation constructions` 1
- `dmg_src_name`: `Pleiades-1A-1B` 5
- `or_src_name`: `Open Street Map` 5

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr789/emsr789-facilities/emsr789-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR789](../README.md).
- AOI outlines: `aoi_number` joins [emsr789-analysis-extent](../emsr789-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
