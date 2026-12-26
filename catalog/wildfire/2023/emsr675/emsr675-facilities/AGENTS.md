# emsr675-facilities: agent guide

EMSR675, Wildfire on Rhodes island, Greece (Greece), activated 2023-07-19. AOIs: 01 Salakos.

Layers `facilitiesA`, `facilitiesL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR675_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 11; `facilitiesL` 8
- `product_type`: `GRA` 19
- `notation`: `Not Applicable` 19
- `det_method`: `Photo-interpretation` 19
- `damage_gra`: `Possibly damaged` 14; `Destroyed` 3; `Damaged` 2
- `obj_type`: `24-Other Civil Engineering Works` 11; `22-Pipelines, Communication and Electricity Lines` 8
- `info`: `2411-Sports grounds` 11; `2214-Long-distance electricity lines` 7; `2224-Local electricity and telecommunication cables` 1
- `dmg_src_name`: `GeoEye-1` 19
- `or_src_name`: `Open Street Map` 19

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr675/emsr675-facilities/emsr675-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR675](../README.md).
- AOI outlines: `aoi_number` joins [emsr675-analysis-extent](../emsr675-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
