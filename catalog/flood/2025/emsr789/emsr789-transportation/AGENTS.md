# emsr789-transportation: agent guide

EMSR789, Flood in Ecuador (Ecuador), activated 2025-02-26. AOIs: 06 Pinas, 11 Olmedo.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR789_AOI06_GRA_PRODUCT_v2.zip`, `EMSR789_AOI11_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 533
- `product_type`: `GRA` 533
- `notation`: `Not Applicable` 533
- `det_method`: `Photo-interpretation` 488; `Not Applicable` 45
- `damage_gra`: `No visible damage` 435; `Not Analysed` 67; `Possibly damaged` 15; `Damaged` 8; `Destroyed` 8
- `obj_type`: `211-Highways, Streets and Roads` 533
- `info`: `21122-Local Road` 380; `21124-Cart Track` 44; `21121-Secondary Road` 43; `21120-Primary Road` 42; `2111-Highways` 24
- `dmg_src_name`: `Pleiades-1A-1B` 533
- `or_src_name`: `Open Street Map` 529; `Pleiades-1A-1B` 4

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr789/emsr789-transportation/emsr789-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR789](../README.md).
- AOI outlines: `aoi_number` joins [emsr789-analysis-extent](../emsr789-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
