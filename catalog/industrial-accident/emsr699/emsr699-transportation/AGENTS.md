# emsr699-transportation: agent guide

EMSR699, Industrial accident in Osijek, Croatia (Croatia), activated 2023-10-09. AOIs: 01 Brijest.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR699_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `transportationL` 3
- `product_type`: `GRA` 3
- `notation`: `Not Applicable` 3
- `det_method`: `Photo-interpretation` 3
- `damage_gra`: `Damaged` 2; `Destroyed` 1
- `obj_type`: `211-Highways, Streets and Roads` 3
- `info`: `21122-Local Road` 2; `21124-Cart Track` 1
- `dmg_src_name`: `Pleiades Neo` 3
- `or_src_name`: `Open Street Map` 2; `ESRI World Imagery` 1

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/industrial-accident/emsr699/emsr699-transportation/emsr699-transportation.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR699](../README.md).
- AOI outlines: `aoi_number` joins [emsr699-analysis-extent](../emsr699-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
