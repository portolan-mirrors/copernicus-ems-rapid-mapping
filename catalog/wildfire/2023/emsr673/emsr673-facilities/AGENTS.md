# emsr673-facilities: agent guide

EMSR673, Wildfire in western Attica, Greece (Greece), activated 2023-07-18. AOIs: 01 Panakto.

Layers `facilitiesL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR673_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `facilitiesL` 28
- `product_type`: `GRA` 28
- `notation`: `Not Applicable` 28
- `det_method`: `Photo-interpretation` 28
- `damage_gra`: `Possibly damaged` 28
- `obj_type`: `22-Pipelines, Communication and Electricity Lines` 28
- `info`: `2214-Long-distance electricity lines` 28
- `dmg_src_name`: `WorldView-2` 28
- `or_src_name`: `Open Street Map` 28

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr673/emsr673-facilities/emsr673-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR673](../README.md).
- AOI outlines: `aoi_number` joins [emsr673-analysis-extent](../emsr673-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
