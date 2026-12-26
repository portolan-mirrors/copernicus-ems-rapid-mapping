# emsr907-facilities: agent guide

EMSR907, Wildfires in Crete Island, Greece (Greece), activated 2026-07-30. AOIs: 01 Agia Galini.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR907_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 4
- `product_type`: `GRA` 4
- `notation`: `Not Applicable` 4
- `det_method`: `Photo-interpretation` 4
- `damage_gra`: `Possibly damaged` 4
- `obj_type`: `23-Complex Constructions on Industrial Sites` 4
- `info`: `2302-Power plant constructions` 4
- `dmg_src_name`: `WorldView-3` 4
- `or_src_name`: `Open Street Map` 4

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr907/emsr907-facilities/emsr907-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR907](../README.md).
- AOI outlines: `aoi_number` joins [emsr907-analysis-extent](../emsr907-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
