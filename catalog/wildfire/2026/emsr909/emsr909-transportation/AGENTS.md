# emsr909-transportation: agent guide

EMSR909, Wildfires in Viotia, Greece (Greece), activated 2026-07-31. AOIs: 01 Vilia.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR909_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 6,606
- `product_type`: `GRA` 6,606
- `notation`: `Not Applicable` 6,606
- `det_method`: `Photo-interpretation` 6,606
- `damage_gra`: `No visible damage` 6,606
- `obj_type`: `211-Highways, Streets and Roads` 6,507; `212-Railways` 89; `213-Airfield` 10
- `info`: `21122-Local Road` 3,632; `21124-Cart Track` 2,327; `21121-Secondary Road` 245; `21120-Primary Road` 172; `2111-Highways` 131; `2121-Long-distance railways` 89; `2130-Airfield runways` 10
- `dmg_src_name`: `SPOT-6-7` 6,606
- `or_src_name`: `Open Street Map` 6,606

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr909/emsr909-transportation/emsr909-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR909](../README.md).
- AOI outlines: `aoi_number` joins [emsr909-analysis-extent](../emsr909-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
