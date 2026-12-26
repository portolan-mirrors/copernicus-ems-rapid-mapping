# emsr884-transportation: agent guide

EMSR884, Earthquake in Venezuela (Venezuela), activated 2026-06-25. AOIs: 02 Caracas, 05 Santa Cruz, 06 Moron, 08 San Felipe, 12 Caraballeda.

Layers `transportationL`, `transportationA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR884_AOI02_GRA_MONIT01_v2.zip`, `EMSR884_AOI02_GRA_PRODUCT_v1.zip`, `EMSR884_AOI05_GRA_PRODUCT_v1.zip`, `EMSR884_AOI06_GRA_MONIT01_v2.zip`, `EMSR884_AOI06_GRA_PRODUCT_v1.zip`, `EMSR884_AOI08_GRA_MONIT01_v2.zip`, `EMSR884_AOI08_GRA_PRODUCT_v1.zip`, `EMSR884_AOI12_GRA_MONIT01_v3.zip`, `EMSR884_AOI12_GRA_MONIT02_v1.zip`, `EMSR884_AOI12_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `transportationL` 46,289; `transportationA` 3
- `product_type`: `GRA` 46,292
- `notation`: `Not Applicable` 46,292
- `det_method`: `Photo-interpretation` 43,163; `Not Applicable` 3,129
- `damage_gra`: `No visible damage` 36,530; `Not Analysed` 9,758; `Damaged` 3; `Destroyed` 1
- `obj_type`: `211-Highways, Streets and Roads` 46,086; `212-Railways` 190; `213-Airfield` 16
- `info`: `21122-Local Road` 35,627; `21120-Primary Road` 5,604; `21121-Secondary Road` 2,022; `2111-Highways` 1,761; `21124-Cart Track` 1,072; `21221-Subway` 126; `2121-Long-distance railways` 64; `2130-Airfield runways` 16
- `dmg_src_name`: `Pleiades Neo` 22,305; `Legion` 11,473; `WorldView-3` 5,104; `<null>` 4,351; `Not Applicable` 2,729; `GeoEye-1` 330
- `or_src_name`: `Open Street Map` 41,247; `<null>` 5,045

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr884/emsr884-transportation/emsr884-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR884](../README.md).
- AOI outlines: `aoi_number` joins [emsr884-analysis-extent](../emsr884-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
