# emsr715-facilities: agent guide

EMSR715, Wildfire in Valparaiso region, Chile (Chile), activated 2024-02-04. AOIs: 01 Valparaiso.

Layers `facilitiesL`, `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR715_AOI01_GRA_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `facilitiesL` 34; `facilitiesA` 5
- `product_type`: `GRA` 39
- `notation`: `Not Applicable` 39
- `det_method`: `Photo-interpretation` 39
- `damage_gra`: `Damaged` 29; `Possibly damaged` 10
- `obj_type`: `22-Pipelines, Communication and Electricity Lines` 34; `24-Other Civil Engineering Works` 5
- `info`: `2214-Long-distance electricity lines` 23; `221-Long-distance pipelines, communication and electricity lines` 8; `2412-Other sport and recreation constructions` 4; `2224-Local electricity and telecommunication cables` 3; `2411-Sports grounds` 1
- `dmg_src_name`: `WorldView-2` 39
- `or_src_name`: `Open Street Map` 39

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr715/emsr715-facilities/emsr715-facilities.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR715](../README.md).
- AOI outlines: `aoi_number` joins [emsr715-analysis-extent](../emsr715-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
