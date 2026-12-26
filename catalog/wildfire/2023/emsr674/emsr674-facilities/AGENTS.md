# emsr674-facilities: agent guide

EMSR674, Wildfire in Eastern Peloponnese Region, Greece (Greece), activated 2023-07-18. AOIs: 01 Isthmia.

Layers `facilitiesL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR674_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesL` 17
- `product_type`: `GRA` 17
- `notation`: `Not Applicable` 17
- `det_method`: `Photo-interpretation` 17
- `damage_gra`: `Possibly damaged` 17
- `obj_type`: `22-Pipelines, Communication and Electricity Lines` 17
- `info`: `221-Long-distance pipelines, communication and electricity lines` 17
- `dmg_src_name`: `Pleiades-1A-1B` 17
- `or_src_name`: `Open Street Map` 17

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr674/emsr674-facilities/emsr674-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR674](../README.md).
- AOI outlines: `aoi_number` joins [emsr674-analysis-extent](../emsr674-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
