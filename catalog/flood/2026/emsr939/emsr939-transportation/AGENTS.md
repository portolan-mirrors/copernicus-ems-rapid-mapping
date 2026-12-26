# emsr939-transportation: agent guide

EMSR939, Flood in Manabi, Ecuador (Ecuador), activated 2026-12-07. AOIs: 01 San Vicente.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR939_AOI01_GRA_MONIT01_v1.zip`, `EMSR939_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 2,034
- `product_type`: `GRA` 2,034
- `notation`: `Not Applicable` 2,034
- `det_method`: `Photo-interpretation` 2,034
- `damage_gra`: `No visible damage` 939; `Not Analysed` 703; `Destroyed` 258; `Damaged` 87; `Possibly damaged` 47
- `obj_type`: `211-Highways, Streets and Roads` 2,025; `213-Airfield` 7; `215-Harbours, waterways, dams and other waterworks ` (ends with U+00A0) 2
- `info`: `21122-Local Road` 1,105; `21124-Cart Track` 789; `2111-Highways` 86; `21120-Primary Road` 45; `2130-Airfield runways` 7; `21510-Harbours` 2
- `dmg_src_name`: `Pleiades Neo` 1,243; `WorldView-3` 791
- `or_src_name`: `Open Street Map` 2,034

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr939/emsr939-transportation/emsr939-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR939](../README.md).
- AOI outlines: `aoi_number` joins [emsr939-analysis-extent](../emsr939-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
