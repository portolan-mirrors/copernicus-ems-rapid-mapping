# emsr898-transportation: agent guide

EMSR898, Wildfire in La Mierla, Spain (Spain), activated 2026-07-20. AOIs: 01 La Mierla, 02 Selas.

Layers `transportationL`, `transportationA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR898_AOI01_GRA_PRODUCT_v1.zip`, `EMSR898_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 13,420; `transportationA` 1
- `product_type`: `GRA` 13,421
- `notation`: `Not Applicable` 13,421
- `det_method`: `Not Applicable` 7,730; `Photo-interpretation` 5,691
- `damage_gra`: `No visible damage` 13,398; `Possibly damaged` 23
- `obj_type`: `211-Highways, Streets and Roads` 13,408; `213-Airfield` 13
- `info`: `21124-Cart Track` 9,998; `21122-Local Road` 2,651; `21121-Secondary Road` 562; `21120-Primary Road` 179; `2111-Highways` 18; `2130-Airfield runways` 13
- `dmg_src_name`: `Legion` 13,421
- `or_src_name`: `Open Street Map` 13,421

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr898/emsr898-transportation/emsr898-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR898](../README.md).
- AOI outlines: `aoi_number` joins [emsr898-analysis-extent](../emsr898-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
