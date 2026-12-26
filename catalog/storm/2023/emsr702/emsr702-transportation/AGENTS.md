# emsr702-transportation: agent guide

EMSR702, Tropical Cyclone LOLA in Vanuatu and Solomon Islands (Vanuatu), activated 2023-10-24. AOIs: 05 Nendo, 13 Pentecoste.

Layers `transportationL`, `transportationA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR702_AOI05_GRA_PRODUCT_v2.zip`, `EMSR702_AOI13_GRA_MONIT01_v1.zip`, `EMSR702_AOI13_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `transportationL` 60; `transportationA` 1
- `product_type`: `GRA` 61
- `notation`: `Not Applicable` 61
- `det_method`: `Photo-interpretation` 60; `Not Applicable` 1
- `damage_gra`: `Possibly damaged` 59; `Damaged` 2
- `obj_type`: `211-Highways, Streets and Roads` 60; `213-Airfield` 1
- `info`: `21122-Local Road` 43; `21121-Secondary Road` 9; `21124-Cart Track` 8; `2130-Airfield runways` 1
- `dmg_src_name`: `Pleiades-1A-1B` 50; `WorldView-2` 11
- `or_src_name`: `Open Street Map` 51; `Pleiades-1A-1B` 10

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2023/emsr702/emsr702-transportation/emsr702-transportation.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR702](../README.md).
- AOI outlines: `aoi_number` joins [emsr702-analysis-extent](../emsr702-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
