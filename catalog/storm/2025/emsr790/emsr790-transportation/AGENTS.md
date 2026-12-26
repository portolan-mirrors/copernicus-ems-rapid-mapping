# emsr790-transportation: agent guide

EMSR790, Storm in La Reunion, France (France), activated 2025-02-27. AOIs: 02 Saint Denis, 03 Saint Benoit.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR790_AOI02_GRA_PRODUCT_v1.zip`, `EMSR790_AOI03_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 4,067
- `product_type`: `GRA` 4,067
- `notation`: `Not Applicable` 4,067
- `det_method`: `Photo-interpretation` 4,067
- `damage_gra`: `No visible damage` 4,063; `Damaged` 4
- `obj_type`: `211-Highways, Streets and Roads` 3,972; `213-Airfield` 95
- `info`: `21122-Local Road` 2,103; `21120-Primary Road` 683; `21121-Secondary Road` 557; `21124-Cart Track` 400; `2111-Highways` 229; `2130-Airfield runways` 95
- `dmg_src_name`: `WorldView-3` 4,067
- `or_src_name`: `Open Street Map` 4,067

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr790/emsr790-transportation/emsr790-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR790](../README.md).
- AOI outlines: `aoi_number` joins [emsr790-analysis-extent](../emsr790-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
