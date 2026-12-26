# emsr715-transportation: agent guide

EMSR715, Wildfire in Valparaiso region, Chile (Chile), activated 2024-02-04. AOIs: 01 Valparaiso, 02 Santa Cruz.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR715_AOI01_GRA_PRODUCT_v3.zip`, `EMSR715_AOI02_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `transportationL` 306
- `product_type`: `GRA` 306
- `notation`: `Not Applicable` 306
- `det_method`: `Photo-interpretation` 306
- `damage_gra`: `Possibly damaged` 261; `Damaged` 45
- `obj_type`: `211-Highways, Streets and Roads` 306
- `info`: `21122-Local Road` 183; `21124-Cart Track` 83; `21120-Primary Road` 35; `21121-Secondary Road` 5
- `dmg_src_name`: `WorldView-2` 211; `Sentinel-2` 95
- `or_src_name`: `Open Street Map` 306

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr715/emsr715-transportation/emsr715-transportation.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR715](../README.md).
- AOI outlines: `aoi_number` joins [emsr715-analysis-extent](../emsr715-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
