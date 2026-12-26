# emsr937-transportation: agent guide

EMSR937, Mass Movement in Manteigas, Portugal (Portugal), activated 2026-11-20. AOIs: 01 Manteigas.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR937_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 347
- `product_type`: `GRA` 347
- `notation`: `Not Applicable` 347
- `det_method`: `Photo-interpretation` 347
- `damage_gra`: `No visible damage` 336; `Possibly damaged` 11
- `obj_type`: `211-Highways, Streets and Roads` 347
- `info`: `21122-Local Road` 231; `21124-Cart Track` 77; `21120-Primary Road` 25; `21121-Secondary Road` 14
- `dmg_src_name`: `Pleiades Neo` 347
- `or_src_name`: `Open Street Map` 347

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/mass-movement/emsr937/emsr937-transportation/emsr937-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR937](../README.md).
- AOI outlines: `aoi_number` joins [emsr937-analysis-extent](../emsr937-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
