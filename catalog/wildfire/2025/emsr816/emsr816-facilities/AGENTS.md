# emsr816-facilities: agent guide

EMSR816, Wildfire in Albania (Albania), activated 2025-07-23. AOIs: 02 Dukat.

Layers `facilitiesL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR816_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesL` 4
- `product_type`: `GRA` 4
- `notation`: `Not Applicable` 4
- `det_method`: `Photo-interpretation` 4
- `damage_gra`: `Possibly damaged` 4
- `obj_type`: `22-Pipelines, Communication and Electricity Lines` 4
- `info`: `2214-Long-distance electricity lines` 4
- `dmg_src_name`: `SPOT-6-7` 4
- `or_src_name`: `Open Street Map` 4

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr816/emsr816-facilities/emsr816-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR816](../README.md).
- AOI outlines: `aoi_number` joins [emsr816-analysis-extent](../emsr816-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
