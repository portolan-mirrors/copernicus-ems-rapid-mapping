# emsr884-facilities: agent guide

EMSR884, Earthquake in Venezuela (Venezuela), activated 2026-06-25. AOIs: 12 Caraballeda.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR884_AOI12_GRA_MONIT01_v3.zip`, `EMSR884_AOI12_GRA_MONIT02_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 12
- `product_type`: `GRA` 12
- `notation`: `Not Applicable` 12
- `det_method`: `Photo-interpretation` 12
- `damage_gra`: `Damaged` 8; `Possibly damaged` 4
- `obj_type`: `24-Other Civil Engineering Works` 10; `23-Complex Constructions on Industrial Sites` 2
- `info`: `2411-Sports grounds` 8; `2302-Power plant constructions` 2; `2412-Other sport and recreation constructions` 2
- `dmg_src_name`: `Legion` 12
- `or_src_name`: `Open Street Map` 12

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr884/emsr884-facilities/emsr884-facilities.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR884](../README.md).
- AOI outlines: `aoi_number` joins [emsr884-analysis-extent](../emsr884-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
