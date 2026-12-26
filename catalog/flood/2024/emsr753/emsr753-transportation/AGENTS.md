# emsr753-transportation: agent guide

EMSR753, Flood in Borno, Nigeria (Nigeria), activated 2024-09-10. AOIs: 01 Maiduguri.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR753_AOI01_GRA_MONIT01_v1.zip`, `EMSR753_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 3,505
- `product_type`: `GRA` 3,505
- `notation`: `Not Applicable` 3,505
- `det_method`: `Photo-interpretation` 3,476; `Not Applicable` 29
- `damage_gra`: `Possibly damaged` 3,499; `Destroyed` 6
- `obj_type`: `211-Highways, Streets and Roads` 3,485; `212-Railways` 20
- `info`: `21122-Local Road` 2,613; `21124-Cart Track` 623; `21121-Secondary Road` 109; `21123-No Driveway` 50; `21120-Primary Road` 46; `2111-Highways` 44; `2121-Long-distance railways` 20
- `dmg_src_name`: `Pleiades-1A-1B` 1,756; `GeoEye-1` 1,749
- `or_src_name`: `Open Street Map` 3,505

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr753/emsr753-transportation/emsr753-transportation.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR753](../README.md).
- AOI outlines: `aoi_number` joins [emsr753-analysis-extent](../emsr753-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
