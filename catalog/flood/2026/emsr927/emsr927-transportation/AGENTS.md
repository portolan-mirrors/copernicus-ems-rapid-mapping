# emsr927-transportation: agent guide

EMSR927, Flood in Nepal (Nepal), activated 2026-08-26. AOIs: 01 Syapru Besi, 02 Timure, 03 Bidur, 05 Phosretar.

Layers `transportationL`, `transportationP`, `transportationA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR927_AOI01_GRA_PRODUCT_v1.zip`, `EMSR927_AOI02_GRA_PRODUCT_v2.zip`, `EMSR927_AOI03_GRA_MONIT01_v1.zip`, `EMSR927_AOI03_GRA_PRODUCT_v1.zip`, `EMSR927_AOI05_GRA_MONIT01_v2.zip`, `EMSR927_AOI05_GRA_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `transportationL` 2,415; `transportationP` 74; `transportationA` 6
- `product_type`: `GRA` 2,495
- `notation`: `Not Applicable` 2,495
- `det_method`: `Photo-interpretation` 2,495
- `damage_gra`: `No visible damage` 1,217; `Destroyed` 819; `Possibly damaged` 267; `Not Analysed` 151; `Damaged` 41
- `obj_type`: `211-Highways, Streets and Roads` 2,361; `214-Bridges, Elevated Highways, Tunnels and Subways` 128; `213-Airfield` 6
- `info`: `21124-Cart Track` 1,667; `21122-Local Road` 317; `21120-Primary Road` 284; `2141-Bridges and elevated highways` 128; `2111-Highways` 80; `997-Not Applicable` 12; `21312-Helipad` 6; `2112-Streets and roads` 1
- `dmg_src_name`: `ALOS` 635; `RESURSP` 579; `Legion` 464; `Pleiades Neo` 350; `Pleiades-1A-1B` 310; `PERUSAT` 119; `WorldView-3` 38
- `or_src_name`: `Open Street Map` 2,327; `ESRI World Imagery` 99; `Pleiades Neo` 61; `Pleiades-1A-1B` 8

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr927/emsr927-transportation/emsr927-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR927](../README.md).
- AOI outlines: `aoi_number` joins [emsr927-analysis-extent](../emsr927-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
