# emsr909-facilities: agent guide

EMSR909, Wildfires in Viotia, Greece (Greece), activated 2026-07-31. AOIs: 01 Vilia.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR909_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 3
- `product_type`: `GRA` 3
- `notation`: `Not Applicable` 3
- `det_method`: `Photo-interpretation` 3
- `damage_gra`: `Possibly damaged` 3
- `obj_type`: `23-Complex Constructions on Industrial Sites` 3
- `info`: `2302-Power plant constructions` 3
- `dmg_src_name`: `SPOT-6-7` 3
- `or_src_name`: `Open Street Map` 3

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr909/emsr909-facilities/emsr909-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR909](../README.md).
- AOI outlines: `aoi_number` joins [emsr909-analysis-extent](../emsr909-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
