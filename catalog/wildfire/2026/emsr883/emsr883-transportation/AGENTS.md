# emsr883-transportation: agent guide

EMSR883, Wildfire in Greenland (Greenland, Denmark), activated 2026-06-16. AOIs: 01 Sisimiut.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR883_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 1
- `product_type`: `GRA` 1
- `notation`: `Not Applicable` 1
- `det_method`: `Photo-interpretation` 1
- `damage_gra`: `No visible damage` 1
- `obj_type`: `211-Highways, Streets and Roads` 1
- `info`: `21122-Local Road` 1
- `dmg_src_name`: `Sentinel-2` 1
- `or_src_name`: `Sentinel-2` 1

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr883/emsr883-transportation/emsr883-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR883](../README.md).
- AOI outlines: `aoi_number` joins [emsr883-analysis-extent](../emsr883-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
