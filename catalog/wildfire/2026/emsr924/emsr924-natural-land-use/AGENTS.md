# emsr924-natural-land-use: agent guide

EMSR924, Wildfire in Friuli, Italy (Italy), activated 2026-08-16. AOIs: 01 Tolmezzo.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR924_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 513
- `product_type`: `GRA` 513
- `notation`: `Not Applicable` 513
- `det_method`: `Automatic extraction` 513
- `damage_gra`: `Affected` 513
- `obj_type`: `3-Forests and Semi-natural Areas` 477; `2-Agricultural Areas` 36
- `info`: `313-Mixed forest` 209; `311-Broad-leaved forest` 102; `324-Transitional woodland shrub` 83; `333-Sparsely vegetated areas` 40; `322-Moors and heathland` 22; `242-Complex cultivation patterns` 20; `312-Coniferous forest` 19; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 16; `331-Beaches, dunes, and sand plains` 2
- `dmg_src_name`: `Legion` 513
- `or_src_name`: `CLC` 513

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr924/emsr924-natural-land-use/emsr924-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR924](../README.md).
- AOI outlines: `aoi_number` joins [emsr924-analysis-extent](../emsr924-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
