# emsr777-transportation: agent guide

EMSR777, Tropical Storm Sara in Belize (Belize), activated 2024-11-15. AOIs: 02 San Ignacio, 03 Benque.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR777_AOI02_GRA_PRODUCT_v1.zip`, `EMSR777_AOI03_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `transportationL` 59
- `product_type`: `GRA` 59
- `notation`: `Not Applicable` 59
- `det_method`: `Not Applicable` 45; `Photo-interpretation` 14
- `damage_gra`: `Possibly damaged` 56; `Damaged` 3
- `obj_type`: `211-Highways, Streets and Roads` 59
- `info`: `21122-Local Road` 38; `21123-No Driveway` 9; `21124-Cart Track` 5; `21120-Primary Road` 3; `2111-Highways` 2; `21121-Secondary Road` 2
- `dmg_src_name`: `WorldView-3` 45; `GeoEye-1` 14
- `or_src_name`: `Open Street Map` 59

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr777/emsr777-transportation/emsr777-transportation.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR777](../README.md).
- AOI outlines: `aoi_number` joins [emsr777-analysis-extent](../emsr777-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
