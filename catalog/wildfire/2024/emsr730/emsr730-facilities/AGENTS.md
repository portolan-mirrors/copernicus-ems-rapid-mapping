# emsr730-facilities: agent guide

EMSR730, Wildfire in Latas, Greece (Greece), activated 2024-06-22. AOIs: 01 Latas.

Layers `facilitiesL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR730_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesL` 1
- `product_type`: `GRA` 1
- `notation`: `Not Applicable` 1
- `det_method`: `Photo-interpretation` 1
- `damage_gra`: `Possibly damaged` 1
- `obj_type`: `22-Pipelines, Communication and Electricity Lines` 1
- `info`: `2214-Long-distance electricity lines` 1
- `dmg_src_name`: `Pleiades-1A-1B` 1
- `or_src_name`: `Open Street Map` 1

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr730/emsr730-facilities/emsr730-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR730](../README.md).
- AOI outlines: `aoi_number` joins [emsr730-analysis-extent](../emsr730-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
