# emsr899-transportation: agent guide

EMSR899, Wildfire in Saumos, France (France), activated 2026-07-22. AOIs: 01 Le Porge.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR899_AOI01_GRA_MONIT01_v2.zip`, `EMSR899_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 22,474
- `product_type`: `GRA` 22,474
- `notation`: `Not Applicable` 22,474
- `det_method`: `Photo-interpretation` 22,474
- `damage_gra`: `Not Analysed` 13,466; `No visible damage` 9,008
- `obj_type`: `211-Highways, Streets and Roads` 22,255; `213-Airfield` 139; `212-Railways` 76; `215-Harbours, waterways, dams and other waterworks ` (ends with U+00A0) 4
- `info`: `21122-Local Road` 14,677; `21124-Cart Track` 5,262; `21121-Secondary Road` 1,320; `21120-Primary Road` 824; `2111-Highways` 172; `2130-Airfield runways` 139; `2121-Long-distance railways` 59; `21220-Tramway` 9; `21210-Railway Yard` 8; `21510-Harbours` 4
- `dmg_src_name`: `Legion` 22,474
- `or_src_name`: `Open Street Map` 22,474

`damage_gra` = `Not Analysed` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr899/emsr899-transportation/emsr899-transportation.parquet')
WHERE "damage_gra" = 'Not Analysed'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR899](../README.md).
- AOI outlines: `aoi_number` joins [emsr899-analysis-extent](../emsr899-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
