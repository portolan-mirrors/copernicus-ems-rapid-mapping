# emsr739-facilities: agent guide

EMSR739, Wildfires in Slovenia (Slovenia), activated 2024-07-18. AOIs: 01 Lipa.

Layers `facilitiesL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR739_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesL` 3
- `product_type`: `GRA` 3
- `notation`: `Not Applicable` 3
- `det_method`: `Photo-interpretation` 3
- `damage_gra`: `Possibly damaged` 3
- `obj_type`: `22-Pipelines, Communication and Electricity Lines` 3
- `info`: `2214-Long-distance electricity lines` 2; `221-Long-distance pipelines, communication and electricity lines` 1
- `dmg_src_name`: `Pleiades-1A-1B` 3
- `or_src_name`: `Open Street Map` 3

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr739/emsr739-facilities/emsr739-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR739](../README.md).
- AOI outlines: `aoi_number` joins [emsr739-analysis-extent](../emsr739-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
