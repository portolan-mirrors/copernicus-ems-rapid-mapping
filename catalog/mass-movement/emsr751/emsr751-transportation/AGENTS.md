# emsr751-transportation: agent guide

EMSR751, Mass movement in Campania Region, Italy (Italy), activated 2024-09-01. AOIs: 01 San Felice a Cancello.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR751_AOI01_GRA_PRODUCT_v1.zip`, `EMSR751_AOI01_REF_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 172
- `product_type`: `REF` 157; `GRA` 15
- `notation`: `Not Applicable` 172
- `det_method`: `Photo-interpretation` 172
- `damage_gra`: `<null>` 157; `Damaged` 15
- `obj_type`: `211-Highways, Streets and Roads` 168; `212-Railways` 4
- `info`: `21124-Cart Track` 129; `21122-Local Road` 39; `2121-Long-distance railways` 4
- `dmg_src_name`: `Not Applicable` 157; `Pleiades-1A-1B` 15
- `or_src_name`: `Open Street Map` 172

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/mass-movement/emsr751/emsr751-transportation/emsr751-transportation.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR751](../README.md).
- AOI outlines: `aoi_number` joins [emsr751-analysis-extent](../emsr751-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
