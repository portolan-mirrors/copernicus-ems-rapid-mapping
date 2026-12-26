# emsr899-facilities: agent guide

EMSR899, Wildfire in Saumos, France (France), activated 2026-07-22. AOIs: 01 Le Porge.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR899_AOI01_GRA_MONIT01_v2.zip`, `EMSR899_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 26
- `product_type`: `GRA` 26
- `notation`: `Not Applicable` 26
- `det_method`: `Photo-interpretation` 26
- `damage_gra`: `Possibly damaged` 19; `Damaged` 7
- `obj_type`: `23-Complex Constructions on Industrial Sites` 17; `24-Other Civil Engineering Works` 9
- `info`: `2302-Power plant constructions` 13; `2301-Constructions for mining or extraction` 4; `2411-Sports grounds` 4; `2412-Other sport and recreation constructions` 2; `241-Sport and recreation constructions` 2; `242-Other civil engineering works not elsewhere classified` 1
- `dmg_src_name`: `Legion` 26
- `or_src_name`: `Open Street Map` 26

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr899/emsr899-facilities/emsr899-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR899](../README.md).
- AOI outlines: `aoi_number` joins [emsr899-analysis-extent](../emsr899-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
