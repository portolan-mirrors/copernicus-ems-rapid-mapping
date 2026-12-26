# emsr752-transportation: agent guide

EMSR752, Wildfires in Saxony-Anhalt, Germany (Germany), activated 2024-09-07. AOIs: 01 Wernigerode, 02 Oranienbaum.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR752_AOI01_GRA_PRODUCT_v1.zip`, `EMSR752_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 24
- `product_type`: `GRA` 24
- `notation`: `Not Applicable` 24
- `det_method`: `Semi-automatic extraction` 19; `Not Applicable` 3; `Photo-interpretation` 2
- `damage_gra`: `Possibly damaged` 24
- `obj_type`: `211-Highways, Streets and Roads` 13; `212-Railways` 11
- `info`: `21124-Cart Track` 13; `2121-Long-distance railways` 11
- `dmg_src_name`: `GeoEye-1` 22; `WorldView-2` 2
- `or_src_name`: `Open Street Map` 24

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr752/emsr752-transportation/emsr752-transportation.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR752](../README.md).
- AOI outlines: `aoi_number` joins [emsr752-analysis-extent](../emsr752-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
