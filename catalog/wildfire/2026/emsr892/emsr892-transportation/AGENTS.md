# emsr892-transportation: agent guide

EMSR892, Wildfire in Andalusia, Spain (Spain), activated 2026-07-10. AOIs: 01 Los Gallardos.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR892_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 2,074
- `product_type`: `GRA` 2,074
- `notation`: `Not Applicable` 2,074
- `det_method`: `Not Applicable` 2,074
- `damage_gra`: `No visible damage` 2,074
- `obj_type`: `211-Highways, Streets and Roads` 2,073; `213-Airfield` 1
- `info`: `21122-Local Road` 957; `21124-Cart Track` 924; `2111-Highways` 129; `21120-Primary Road` 60; `21121-Secondary Road` 3; `2130-Airfield runways` 1
- `dmg_src_name`: `Legion` 2,074
- `or_src_name`: `Open Street Map` 2,074

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr892/emsr892-transportation/emsr892-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR892](../README.md).
- AOI outlines: `aoi_number` joins [emsr892-analysis-extent](../emsr892-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
