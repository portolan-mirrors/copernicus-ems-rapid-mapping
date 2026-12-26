# emsr736-facilities: agent guide

EMSR736, Wildfire in Gjirokastra and Vlora, Albania (Albania), activated 2024-07-10. AOIs: 01 Frashtan.

Layers `facilitiesL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR736_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesL` 3
- `product_type`: `GRA` 3
- `notation`: `Not Applicable` 3
- `det_method`: `Photo-interpretation` 3
- `damage_gra`: `Possibly damaged` 3
- `obj_type`: `22-Pipelines, Communication and Electricity Lines` 3
- `info`: `2214-Long-distance electricity lines` 3
- `dmg_src_name`: `SPOT-6-7` 3
- `or_src_name`: `Open Street Map` 3

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr736/emsr736-facilities/emsr736-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR736](../README.md).
- AOI outlines: `aoi_number` joins [emsr736-analysis-extent](../emsr736-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
