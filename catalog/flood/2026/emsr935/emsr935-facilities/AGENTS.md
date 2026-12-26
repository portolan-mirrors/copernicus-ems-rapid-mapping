# emsr935-facilities: agent guide

EMSR935, Flood in Alicante-Valencia Regions, Spain (Spain), activated 2026-10-19. AOIs: 02 Gandia.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR935_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 7
- `product_type`: `GRA` 7
- `notation`: `Not Applicable` 7
- `det_method`: `Photo-interpretation` 7
- `damage_gra`: `Possibly damaged` 7
- `obj_type`: `24-Other Civil Engineering Works` 6; `215-Harbours, waterways, dams and other waterworks` 1
- `info`: `2412-Other sport and recreation constructions` 4; `2411-Sports grounds` 2; `21512-Settling Basin` 1
- `dmg_src_name`: `GeoEye-1` 7
- `or_src_name`: `Open Street Map` 7

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr935/emsr935-facilities/emsr935-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR935](../README.md).
- AOI outlines: `aoi_number` joins [emsr935-analysis-extent](../emsr935-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
