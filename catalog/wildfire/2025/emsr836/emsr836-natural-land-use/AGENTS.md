# emsr836-natural-land-use: agent guide

EMSR836, Wildfires in Montenegro (Montenegro), activated 2025-08-15. AOIs: 01 Podgorica Region, 02 Korita, 03 Dresaj, 04 Danilovgrad North, 05 Rastovac, 06 Canj Kufin.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR836_AOI01_GRA_PRODUCT_v2.zip`, `EMSR836_AOI02_GRA_PRODUCT_v1.zip`, `EMSR836_AOI03_GRA_PRODUCT_v1.zip`, `EMSR836_AOI04_GRA_PRODUCT_v2.zip`, `EMSR836_AOI05_GRA_PRODUCT_v1.zip`, `EMSR836_AOI06_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 2,503
- `product_type`: `GRA` 2,503
- `notation`: `Not Applicable` 2,503
- `det_method`: `Automatic extraction` 2,503
- `damage_gra`: `Affected` 2,503
- `obj_type`: `3-Forests and Semi-natural Areas` 1,997; `2-Agricultural Areas` 479; `998-Other` 27
- `info`: `311-Broad-leaved forest` 833; `324-Transitional woodland shrub` 660; `243-Land principally occupied by agriculture, with significant areas of natural vegetation` 392; `333-Sparsely vegetated areas` 357; `242-Complex cultivation patterns` 76; `321-Natural grassland` 34; `332-Bare rock` 32; `312-Coniferous forest` 29; `998-Other` 27; `313-Mixed forest` 26; `334-Burnt areas` 25; `231-Pastures` 11; `323-Sclerophyllous vegetation` 1
- `dmg_src_name`: `SPOT-6-7` 1,731; `GeoEye-1` 480; `Legion` 292
- `or_src_name`: `CLC` 2,503

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr836/emsr836-natural-land-use/emsr836-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR836](../README.md).
- AOI outlines: `aoi_number` joins [emsr836-analysis-extent](../emsr836-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
