# emsr850-transportation: agent guide

EMSR850, Flood in  Albania (Albania), activated 2025-11-19. AOIs: 03 Mamurras, 05 Novosele.

Layers `transportationL`, `transportationA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR850_AOI03_GRA_PRODUCT_v1.zip`, `EMSR850_AOI05_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 2,165; `transportationA` 1
- `product_type`: `GRA` 2,166
- `notation`: `Not Applicable` 2,166
- `det_method`: `Photo-interpretation` 1,630; `Not Applicable` 536
- `damage_gra`: `No visible damage` 2,127; `Possibly damaged` 38; `Damaged` 1
- `obj_type`: `211-Highways, Streets and Roads` 2,142; `212-Railways` 23; `213-Airfield` 1
- `info`: `21122-Local Road` 1,742; `21124-Cart Track` 225; `2111-Highways` 127; `21120-Primary Road` 37; `2121-Long-distance railways` 23; `21121-Secondary Road` 10; `2130-Airfield runways` 1; `21110-Toll` 1
- `dmg_src_name`: `PlanetScope` 2,166
- `or_src_name`: `Open Street Map` 2,165; `CLC` 1

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr850/emsr850-transportation/emsr850-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR850](../README.md).
- AOI outlines: `aoi_number` joins [emsr850-analysis-extent](../emsr850-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
