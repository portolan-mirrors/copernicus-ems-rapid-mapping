# emsr888-facilities: agent guide

EMSR888, Wildfires in Les Gavarres, Spain (Spain), activated 2026-07-03. AOIs: 01 Santa Cristina d'Aro.

Layers `facilitiesA`, `facilitiesL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR888_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 2; `facilitiesL` 2
- `product_type`: `GRA` 4
- `notation`: `Not Applicable` 4
- `det_method`: `Semi-automatic extraction` 4
- `damage_gra`: `Damaged` 2; `Possibly damaged` 2
- `obj_type`: `24-Other Civil Engineering Works` 2; `22-Pipelines, Communication and Electricity Lines` 2
- `info`: `2411-Sports grounds` 2; `2214-Long-distance electricity lines` 2
- `dmg_src_name`: `Legion` 4
- `or_src_name`: `Open Street Map` 4

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr888/emsr888-facilities/emsr888-facilities.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR888](../README.md).
- AOI outlines: `aoi_number` joins [emsr888-analysis-extent](../emsr888-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
