# emsr858-transportation: agent guide

EMSR858, Flood in  Southern Italy (Italy), activated 2026-01-19. AOIs: 08 Muravera, 10 Orosei, 12 Capo Comino, 14 Capoterra.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR858_AOI08_GRA_PRODUCT_v1.zip`, `EMSR858_AOI10_GRA_PRODUCT_v1.zip`, `EMSR858_AOI12_GRA_PRODUCT_v1.zip`, `EMSR858_AOI14_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `transportationL` 5,483
- `product_type`: `GRA` 5,483
- `notation`: `Not Applicable` 5,483
- `det_method`: `Photo-interpretation` 5,073; `Not Applicable` 410
- `damage_gra`: `No visible damage` 4,946; `Not Analysed` 456; `Possibly damaged` 54; `Damaged` 23; `Destroyed` 4
- `obj_type`: `211-Highways, Streets and Roads` 5,483
- `info`: `21122-Local Road` 2,949; `21124-Cart Track` 1,999; `21120-Primary Road` 323; `21121-Secondary Road` 171; `2111-Highways` 41
- `dmg_src_name`: `Pleiades-1A-1B` 2,456; `WorldView-2` 1,642; `Pleiades Neo` 973; `Not Applicable` 412
- `or_src_name`: `Open Street Map` 5,483

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr858/emsr858-transportation/emsr858-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR858](../README.md).
- AOI outlines: `aoi_number` joins [emsr858-analysis-extent](../emsr858-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
