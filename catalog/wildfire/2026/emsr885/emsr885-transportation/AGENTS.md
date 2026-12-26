# emsr885-transportation: agent guide

EMSR885, Wildfire in Aragon, Spain (Spain), activated 2026-06-25. AOIs: 01 San Esteban de Litera.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR885_AOI01_GRA_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `transportationL` 757
- `product_type`: `GRA` 757
- `notation`: `Not Applicable` 757
- `det_method`: `Photo-interpretation` 757
- `damage_gra`: `No visible damage` 699; `Possibly damaged` 40; `Damaged` 11; `Destroyed` 7
- `obj_type`: `211-Highways, Streets and Roads` 757
- `info`: `21124-Cart Track` 488; `21122-Local Road` 255; `21121-Secondary Road` 13; `21120-Primary Road` 1
- `dmg_src_name`: `Legion` 757
- `or_src_name`: `Open Street Map` 757

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr885/emsr885-transportation/emsr885-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR885](../README.md).
- AOI outlines: `aoi_number` joins [emsr885-analysis-extent](../emsr885-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
