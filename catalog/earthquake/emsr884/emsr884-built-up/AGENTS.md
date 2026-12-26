# emsr884-built-up: agent guide

EMSR884, Earthquake in Venezuela (Venezuela), activated 2026-06-25. AOIs: 02 Caracas, 05 Santa Cruz, 06 Moron, 08 San Felipe, 12 Caraballeda.

Layers `builtUpP`, `builtUpA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR884_AOI02_GRA_MONIT01_v2.zip`, `EMSR884_AOI02_GRA_PRODUCT_v1.zip`, `EMSR884_AOI05_GRA_PRODUCT_v1.zip`, `EMSR884_AOI06_GRA_MONIT01_v2.zip`, `EMSR884_AOI06_GRA_PRODUCT_v1.zip`, `EMSR884_AOI08_GRA_PRODUCT_v1.zip`, `EMSR884_AOI12_GRA_MONIT01_v3.zip`, `EMSR884_AOI12_GRA_MONIT02_v1.zip`, `EMSR884_AOI12_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `builtUpP` 5,706; `builtUpA` 355
- `product_type`: `GRA` 6,061
- `notation`: `Building point` 5,706; `Building block` 355
- `det_method`: `Photo-interpretation` 6,015; `Not Applicable` 46
- `damage_gra`: `Possibly damaged` 2,899; `Damaged` 1,771; `Destroyed` 1,391
- `obj_type`: `995-Unclassified` 4,829; `11-Residential Buildings` 738; `12-Non-residential Buildings` 494
- `info`: `997-Not Applicable` 5,567; `127-Other non-residential buildings` 480; `1251-Industrial buildings` 6; `125-Industrial buildings and warehouses` 5; `122-Office buildings` 3
- `dmg_src_name`: `Legion` 5,934; `Pleiades Neo` 77; `GeoEye-1` 47; `WorldView-3` 3
- `or_src_name`: `Overture` 4,902; `Pleiades Neo` 805; `Open Street Map` 183; `<null>` 128; `ESRI World Imagery` 42; `Legion` 1

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr884/emsr884-built-up/emsr884-built-up.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR884](../README.md).
- AOI outlines: `aoi_number` joins [emsr884-analysis-extent](../emsr884-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/built-up-damage](../../../combined/built-up-damage/README.md); `activation` = 'EMSR884' selects these rows.
