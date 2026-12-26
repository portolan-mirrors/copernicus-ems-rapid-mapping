# emsr852-natural-land-use: agent guide

EMSR852, Wildfire in New Caledonia (France, New Caledonia), activated 2025-12-07. AOIs: 01 Isle of Pines.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR852_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 80
- `product_type`: `GRA` 80
- `notation`: `Not Applicable` 80
- `det_method`: `Automatic extraction` 80
- `damage_gra`: `Affected` 80
- `obj_type`: `3-Forests and Semi-natural Areas` 75; `4-Wetlands` 5
- `info`: `311-Broad-leaved forest` 66; `31-Forests` 9; `411-Inland marshes` 5
- `dmg_src_name`: `Legion` 80
- `or_src_name`: `Copernicus Global Land Cover` 80

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr852/emsr852-natural-land-use/emsr852-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR852](../README.md).
- AOI outlines: `aoi_number` joins [emsr852-analysis-extent](../emsr852-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
