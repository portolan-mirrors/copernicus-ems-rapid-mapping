# emsr813-transportation: agent guide

EMSR813, Flood in Ecuador (Ecuador), activated 2025-07-08. AOIs: 01 Cumbaratza.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR813_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 156
- `product_type`: `GRA` 156
- `notation`: `Not Applicable` 156
- `det_method`: `Photo-interpretation` 156
- `damage_gra`: `No visible damage` 150; `Not Analysed` 2; `Damaged` 2; `Possibly damaged` 1; `Destroyed` 1
- `obj_type`: `211-Highways, Streets and Roads` 151; `214-Bridges, Elevated Highways, Tunnels and Subways` 4; `213-Airfield` 1
- `info`: `21122-Local Road` 125; `21124-Cart Track` 11; `21120-Primary Road` 8; `2111-Highways` 7; `2141-Bridges and elevated highways` 4; `2130-Airfield runways` 1
- `dmg_src_name`: `Pleiades-1A-1B` 156
- `or_src_name`: `Open Street Map` 152; `WorldView-3` 4

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr813/emsr813-transportation/emsr813-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR813](../README.md).
- AOI outlines: `aoi_number` joins [emsr813-analysis-extent](../emsr813-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
