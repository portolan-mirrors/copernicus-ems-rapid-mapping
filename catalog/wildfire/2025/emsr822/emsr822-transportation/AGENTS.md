# emsr822-transportation: agent guide

EMSR822, Wildfire in Bulgaria and Republic of Serbia (Bulgaria), activated 2025-07-26. AOIs: 02 Strumiany.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR822_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 249
- `product_type`: `GRA` 249
- `notation`: `Not Applicable` 249
- `det_method`: `Photo-interpretation` 249
- `damage_gra`: `No visible damage` 249
- `obj_type`: `211-Highways, Streets and Roads` 249
- `info`: `21124-Cart Track` 136; `21122-Local Road` 113
- `dmg_src_name`: `GeoEye-1` 249
- `or_src_name`: `Open Street Map` 249

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr822/emsr822-transportation/emsr822-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR822](../README.md).
- AOI outlines: `aoi_number` joins [emsr822-analysis-extent](../emsr822-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
