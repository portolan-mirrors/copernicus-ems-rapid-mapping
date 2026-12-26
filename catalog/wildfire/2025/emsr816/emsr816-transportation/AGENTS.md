# emsr816-transportation: agent guide

EMSR816, Wildfire in Albania (Albania), activated 2025-07-23. AOIs: 01 Gure Lure, 02 Dukat.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR816_AOI01_GRA_PRODUCT_v1.zip`, `EMSR816_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 453
- `product_type`: `GRA` 453
- `notation`: `Not Applicable` 453
- `det_method`: `Photo-interpretation` 453
- `damage_gra`: `No visible damage` 450; `Possibly damaged` 3
- `obj_type`: `211-Highways, Streets and Roads` 453
- `info`: `21122-Local Road` 258; `21124-Cart Track` 180; `21120-Primary Road` 13; `21121-Secondary Road` 2
- `dmg_src_name`: `SPOT-6-7` 279; `Pleiades-1A-1B` 174
- `or_src_name`: `Open Street Map` 453

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr816/emsr816-transportation/emsr816-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR816](../README.md).
- AOI outlines: `aoi_number` joins [emsr816-analysis-extent](../emsr816-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
