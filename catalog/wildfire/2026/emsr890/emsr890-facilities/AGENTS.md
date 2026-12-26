# emsr890-facilities: agent guide

EMSR890, Wildfire in Diois, France (France), activated 2026-07-07. AOIs: 01 Die.

Layers `facilitiesL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR890_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesL` 12
- `product_type`: `GRA` 12
- `notation`: `Not Applicable` 12
- `det_method`: `Photo-interpretation` 12
- `damage_gra`: `Possibly damaged` 12
- `obj_type`: `22-Pipelines, Communication and Electricity Lines` 12
- `info`: `2214-Long-distance electricity lines` 12
- `dmg_src_name`: `Legion` 12
- `or_src_name`: `Open Street Map` 12

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr890/emsr890-facilities/emsr890-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR890](../README.md).
- AOI outlines: `aoi_number` joins [emsr890-analysis-extent](../emsr890-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
