# emsr814-transportation: agent guide

EMSR814, Earthquake in Guatemala (Guatemala), activated 2025-07-09. AOIs: 03 Santa maria de Jesus, 11 Amatitlan, 12 Palin, 14 Volcan de Agua, 15 Santa maria de Jesus East.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR814_AOI03_GRA_PRODUCT_v1.zip`, `EMSR814_AOI11_GRA_MONIT02_v1.zip`, `EMSR814_AOI12_GRA_MONIT01_v1.zip`, `EMSR814_AOI12_GRA_MONIT02_v1.zip`, `EMSR814_AOI12_GRA_PRODUCT_v2.zip`, `EMSR814_AOI14_GRA_PRODUCT_v1.zip`, `EMSR814_AOI15_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 5,544
- `product_type`: `GRA` 5,544
- `notation`: `Not Applicable` 5,544
- `det_method`: `Photo-interpretation` 4,019; `Not Applicable` 1,525
- `damage_gra`: `No visible damage` 5,161; `Not Analysed` 284; `Damaged` 87; `Possibly damaged` 12
- `obj_type`: `211-Highways, Streets and Roads` 5,525; `212-Railways` 19
- `info`: `21122-Local Road` 4,668; `21124-Cart Track` 528; `2111-Highways` 206; `21121-Secondary Road` 90; `21120-Primary Road` 30; `2121-Long-distance railways` 19; `997-Not Applicable` 3
- `dmg_src_name`: `Pleiades Neo` 3,691; `Pleiades-1A-1B` 1,788; `WorldView-2` 65
- `or_src_name`: `Open Street Map` 5,541; `Pleiades Neo` 3

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr814/emsr814-transportation/emsr814-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR814](../README.md).
- AOI outlines: `aoi_number` joins [emsr814-analysis-extent](../emsr814-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
