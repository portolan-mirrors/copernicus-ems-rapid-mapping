# emsr705-facilities: agent guide

EMSR705, Flood in Tuscany region, Italy (Italy), activated 2023-11-03. AOIs: 04 Quarrata, 06 Montemurlo.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR705_AOI04_GRA_PRODUCT_v1.zip`, `EMSR705_AOI06_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 17
- `product_type`: `GRA` 17
- `notation`: `Not Applicable` 17
- `det_method`: `Photo-interpretation` 17
- `damage_gra`: `Possibly damaged` 11; `Damaged` 6
- `obj_type`: `24-Other Civil Engineering Works` 15; `23-Complex Constructions on Industrial Sites` 2
- `info`: `2411-Sports grounds` 10; `2412-Other sport and recreation constructions` 5; `2301-Constructions for mining or extraction` 2
- `dmg_src_name`: `Pleiades-1A-1B` 17
- `or_src_name`: `Open Street Map` 17

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr705/emsr705-facilities/emsr705-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR705](../README.md).
- AOI outlines: `aoi_number` joins [emsr705-analysis-extent](../emsr705-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
