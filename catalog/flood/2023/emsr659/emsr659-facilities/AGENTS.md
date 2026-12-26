# emsr659-facilities: agent guide

EMSR659, Flood in Emilia-Romagna, Italy (Italy), activated 2023-05-03. AOIs: 01 Spazzate-Sassatelli, 02 Lamone-Faenza, 03 Bagnacavallo, 04 Idice-Molinella.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR659_AOI01_GRA_PRODUCT_v2.zip`, `EMSR659_AOI02_GRA_PRODUCT_v2.zip`, `EMSR659_AOI03_GRA_PRODUCT_v1.zip`, `EMSR659_AOI04_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 14
- `product_type`: `GRA` 14
- `notation`: `Not Applicable` 14
- `det_method`: `Photo-interpretation` 14
- `damage_gra`: `Possibly damaged` 8; `Damaged` 6
- `obj_type`: `24-Other Civil Engineering Works` 6; `23-Complex Constructions on Industrial Sites` 5; `215-Harbours, waterways, dams and other waterworks` 3
- `info`: `2302-Power plant constructions` 5; `2412-Other sport and recreation constructions` 4; `21512-Settling Basin` 3; `2411-Sports grounds` 2
- `dmg_src_name`: `Aerial Imagery` 14
- `or_src_name`: `Open Street Map` 8; `ESRI World Imagery` 6

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr659/emsr659-facilities/emsr659-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR659](../README.md).
- AOI outlines: `aoi_number` joins [emsr659-analysis-extent](../emsr659-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
