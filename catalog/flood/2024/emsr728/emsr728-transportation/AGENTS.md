# emsr728-transportation: agent guide

EMSR728, Flood in Germany (Germany), activated 2024-05-30. AOIs: 09 Bogen.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR728_AOI09_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 135
- `product_type`: `GRA` 135
- `notation`: `Not Applicable` 135
- `det_method`: `Not Applicable` 68; `Photo-interpretation` 67
- `damage_gra`: `Possibly damaged` 132; `966` 3
- `obj_type`: `211-Highways, Streets and Roads` 135
- `info`: `21124-Cart Track` 96; `21123-No Driveway` 32; `21122-Local Road` 5; `21121-Secondary Road` 1; `21120-Primary Road` 1
- `dmg_src_name`: `Pleiades-1A-1B` 135
- `or_src_name`: `Open Street Map` 135

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr728/emsr728-transportation/emsr728-transportation.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR728](../README.md).
- AOI outlines: `aoi_number` joins [emsr728-analysis-extent](../emsr728-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
