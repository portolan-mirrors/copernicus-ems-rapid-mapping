# emsr667-facilities: agent guide

EMSR667, Wildfire in Caceres, Spain (Spain), activated 2023-05-19. AOIs: 01 Pinofranqueado.

Layers `facilitiesL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR667_AOI01_GRA_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `facilitiesL` 9
- `product_type`: `GRA` 9
- `notation`: `Not Applicable` 9
- `det_method`: `Photo-interpretation` 9
- `damage_gra`: `Possibly damaged` 5; `Damaged` 4
- `obj_type`: `22-Pipelines, Communication and Electricity Lines` 9
- `info`: `2224-Local electricity and telecommunication cables` 5; `2214-Long-distance electricity lines` 4
- `dmg_src_name`: `SPOT-6-7` 9
- `or_src_name`: `Open Street Map` 9

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr667/emsr667-facilities/emsr667-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR667](../README.md).
- AOI outlines: `aoi_number` joins [emsr667-analysis-extent](../emsr667-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
