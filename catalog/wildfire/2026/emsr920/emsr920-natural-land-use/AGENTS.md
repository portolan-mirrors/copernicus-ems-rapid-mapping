# emsr920-natural-land-use: agent guide

EMSR920, Wildfire in Huertgen Forest, Germany and Belgium (Germany, Belgium), activated 2026-08-14. AOIs: 01 Huertgen Forest, 03 Hautes - Fagnes.

Layers `naturalLandUseA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR920_AOI01_GRA_PRODUCT_v1.zip`, `EMSR920_AOI03_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `naturalLandUseA` 189
- `product_type`: `GRA` 189
- `notation`: `Not Applicable` 189
- `det_method`: `Automatic extraction` 189
- `damage_gra`: `Affected` 189
- `obj_type`: `3-Forests and Semi-natural Areas` 182; `4-Wetlands` 5; `2-Agricultural Areas` 2
- `info`: `312-Coniferous forest` 93; `311-Broad-leaved forest` 71; `313-Mixed forest` 14; `412-Peatbogs` 5; `324-Transitional woodland shrub` 4; `231-Pastures` 2
- `dmg_src_name`: `WorldView-3` 147; `GeoSat-2` 42
- `or_src_name`: `CLC` 189

`damage_gra` = `Affected` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr920/emsr920-natural-land-use/emsr920-natural-land-use.parquet')
WHERE "damage_gra" = 'Affected'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR920](../README.md).
- AOI outlines: `aoi_number` joins [emsr920-analysis-extent](../emsr920-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
