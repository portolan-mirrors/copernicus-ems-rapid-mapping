# emsr858-facilities: agent guide

EMSR858, Flood in  Southern Italy (Italy), activated 2026-01-19. AOIs: 12 Capo Comino.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR858_AOI12_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 1
- `product_type`: `GRA` 1
- `notation`: `Not Applicable` 1
- `det_method`: `Photo-interpretation` 1
- `damage_gra`: `Possibly damaged` 1
- `obj_type`: `215-Harbours, waterways, dams and other waterworks` 1
- `info`: `21512-Settling Basin` 1
- `dmg_src_name`: `WorldView-2` 1
- `or_src_name`: `Open Street Map` 1

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr858/emsr858-facilities/emsr858-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR858](../README.md).
- AOI outlines: `aoi_number` joins [emsr858-analysis-extent](../emsr858-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
