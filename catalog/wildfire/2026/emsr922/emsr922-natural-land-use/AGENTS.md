# emsr922-natural-land-use: agent guide

EMSR922, Wildfire in Montenegro and Bosnia and Herzegovina (Bosnia and Herzegovina, Montenegro), activated 2026-08-15. AOIs: 02 Gjerana, 04 Klopot Momce i Krzanja.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR922_AOI02_GRA_PRODUCT_v1.zip`, `EMSR922_AOI04_GRA_MONIT01_v1.zip`, `EMSR922_AOI04_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 3,416
- `product_type`: `GRA` 3,416
- `notation`: `Not Applicable` 3,416
- `det_method`: `Automatic extraction` 3,416
- `damage_gra`: `Affected` 3,416
- `obj_type`: `3-Forests and Semi-natural Areas` 3,269; `2-Agricultural Areas` 146; `4-Wetlands` 1
- `info`: `311-Broad-leaved forest` 1,991; `324-Transitional woodland shrub` 785; `333-Sparsely vegetated areas` 369; `321-Natural grassland` 124; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 92; `242-Complex cultivation patterns` 54; `411-Inland marshes` 1
- `dmg_src_name`: `Legion` 3,416
- `or_src_name`: `CLC` 3,416

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr922/emsr922-natural-land-use/emsr922-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR922](../README.md).
- AOI outlines: `aoi_number` joins [emsr922-analysis-extent](../emsr922-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
