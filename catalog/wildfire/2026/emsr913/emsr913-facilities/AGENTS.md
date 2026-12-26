# emsr913-facilities: agent guide

EMSR913, Wildfire in Huelva, Spain (Spain), activated 2026-08-07. AOIs: 01 Niebla.

Layers `facilitiesL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR913_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesL` 22
- `product_type`: `GRA` 22
- `notation`: `Not Applicable` 22
- `det_method`: `Photo-interpretation` 22
- `damage_gra`: `Possibly damaged` 22
- `obj_type`: `22-Pipelines, Communication and Electricity Lines` 22
- `info`: `2214-Long-distance electricity lines` 22
- `dmg_src_name`: `WorldView-3` 22
- `or_src_name`: `Open Street Map` 22

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr913/emsr913-facilities/emsr913-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR913](../README.md).
- AOI outlines: `aoi_number` joins [emsr913-analysis-extent](../emsr913-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
