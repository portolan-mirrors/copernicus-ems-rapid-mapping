# emsr934-transportation: agent guide

EMSR934, Earthquake in Los Santos, Panama (Panama), activated 2026-10-09. AOIs: 03 Santiago de Veraguas, 05 Tonosí, 06 Penonomé, 08 Llano de Piedras.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR934_AOI03_GRA_PRODUCT_v1.zip`, `EMSR934_AOI05_GRA_PRODUCT_v1.zip`, `EMSR934_AOI06_GRA_PRODUCT_v2.zip`, `EMSR934_AOI08_GRA_MONIT01_v1.zip`, `EMSR934_AOI08_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 3,477
- `product_type`: `GRA` 3,477
- `notation`: `Not Applicable` 3,477
- `det_method`: `Photo-interpretation` 3,369; `Not Applicable` 108
- `damage_gra`: `No visible damage` 3,369; `Not Analysed` 108
- `obj_type`: `211-Highways, Streets and Roads` 3,476; `213-Airfield` 1
- `info`: `21122-Local Road` 2,853; `21120-Primary Road` 193; `2111-Highways` 182; `21124-Cart Track` 168; `21121-Secondary Road` 80; `2130-Airfield runways` 1
- `dmg_src_name`: `GeoEye-1` 2,240; `Pleiades Neo` 1,101; `Not Applicable` 108; `<null>` 28
- `or_src_name`: `Open Street Map` 3,477

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr934/emsr934-transportation/emsr934-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR934](../README.md).
- AOI outlines: `aoi_number` joins [emsr934-analysis-extent](../emsr934-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
