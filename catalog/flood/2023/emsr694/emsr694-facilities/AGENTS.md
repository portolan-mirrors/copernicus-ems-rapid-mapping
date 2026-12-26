# emsr694-facilities: agent guide

EMSR694, Flood in Spain (Spain), activated 2023-09-07. AOIs: 03 El Alamo.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR694_AOI03_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 1
- `product_type`: `GRA` 1
- `notation`: `Not Applicable` 1
- `det_method`: `Photo-interpretation` 1
- `damage_gra`: `Damaged` 1
- `obj_type`: `23-Complex Constructions on Industrial Sites` 1
- `info`: `2301-Constructions for mining or extraction` 1
- `dmg_src_name`: `Pleiades-1A-1B` 1
- `or_src_name`: `Pleiades-1A-1B` 1

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr694/emsr694-facilities/emsr694-facilities.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR694](../README.md).
- AOI outlines: `aoi_number` joins [emsr694-analysis-extent](../emsr694-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
