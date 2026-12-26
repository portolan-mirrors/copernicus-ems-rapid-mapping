# emsr800-transportation: agent guide

EMSR800, Flood in Lombardy - Italy (Italy), activated 2025-04-18. AOIs: 01 San Sebastiano da Po.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR800_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 131
- `product_type`: `GRA` 131
- `notation`: `Not Applicable` 131
- `det_method`: `Photo-interpretation` 131
- `damage_gra`: `No visible damage` 126; `Possibly damaged` 4; `Damaged` 1
- `obj_type`: `211-Highways, Streets and Roads` 111; `214-Bridges, Elevated Highways, Tunnels and Subways` 12; `212-Railways` 8
- `info`: `21124-Cart Track` 58; `21122-Local Road` 24; `21120-Primary Road` 21; `2141-Bridges and elevated highways` 12; `2121-Long-distance railways` 8; `21121-Secondary Road` 8
- `dmg_src_name`: `Pleiades-1A-1B` 131
- `or_src_name`: `Open Street Map` 119; `WorldView-2` 12

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr800/emsr800-transportation/emsr800-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR800](../README.md).
- AOI outlines: `aoi_number` joins [emsr800-analysis-extent](../emsr800-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
