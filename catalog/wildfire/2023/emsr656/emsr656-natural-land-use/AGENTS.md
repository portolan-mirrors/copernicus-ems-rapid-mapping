# emsr656-natural-land-use: agent guide

EMSR656, Fire in Castellon and Teruel provinces, Spain (Spain), activated 2023-03-24. AOIs: 01 Villanueva de Viver.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR656_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 7,002
- `product_type`: `GRA` 7,002
- `notation`: `Not Applicable` 7,002
- `det_method`: `Automatic extraction` 7,002
- `damage_gra`: `Moderate damage` 4,736; `Negligible to slight damage` 1,593; `High damage` 673
- `obj_type`: `3-Forests and Semi-natural Areas` 6,430; `2-Agricultural Areas` 569; `998-Other` 3
- `info`: `312-Coniferous forest` 3,075; `323-Sclerophyllous vegetation` 1,939; `324-Transitional woodland shrub` 992; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 337; `313-Mixed forest` 240; `242-Complex cultivation patterns` 177; `321-Natural grassland` 128; `223-Olive groves` 55; `311-Broad-leaved forest` 54; `998-Other` 3; `332-Bare rock` 2
- `dmg_src_name`: `GeoEye-1` 7,002
- `or_src_name`: `CLC` 7,002

`damage_gra` = `Moderate damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr656/emsr656-natural-land-use/emsr656-natural-land-use.parquet')
WHERE "damage_gra" = 'Moderate damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR656](../README.md).
- AOI outlines: `aoi_number` joins [emsr656-analysis-extent](../emsr656-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
