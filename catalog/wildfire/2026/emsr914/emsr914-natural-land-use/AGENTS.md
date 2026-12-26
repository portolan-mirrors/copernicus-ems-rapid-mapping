# emsr914-natural-land-use: agent guide

EMSR914, Wildfire in Serbia (Serbia), activated 2026-08-08. AOIs: 02 Kovin-Deliblato Sands, 03 Zajecar-Gabrovnica, 04 Lukovo.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR914_AOI02_GRA_PRODUCT_v1.zip`, `EMSR914_AOI03_GRA_PRODUCT_v1.zip`, `EMSR914_AOI04_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 4,115
- `product_type`: `GRA` 4,115
- `notation`: `Not Applicable` 4,115
- `det_method`: `Automatic extraction` 4,115
- `damage_gra`: `Affected` 4,115
- `obj_type`: `3-Forests and Semi-natural Areas` 4,042; `2-Agricultural Areas` 69; `998-Other` 4
- `info`: `311-Broad-leaved forest` 2,296; `313-Mixed forest` 645; `324-Transitional woodland shrub` 547; `312-Coniferous forest` 239; `321-Natural grassland` 170; `31-Forests` 139; `211-Non-irrigated arable land` 30; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 15; `231-Pastures` 14; `242-Complex cultivation patterns` 10; `32-Shrub and/or herbaceous vegetation association` 6; `998-Other` 4
- `dmg_src_name`: `Legion` 3,154; `GeoSat-2` 961
- `or_src_name`: `CLC` 3,154; `Copernicus Global Land Cover` 961

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr914/emsr914-natural-land-use/emsr914-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR914](../README.md).
- AOI outlines: `aoi_number` joins [emsr914-analysis-extent](../emsr914-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
