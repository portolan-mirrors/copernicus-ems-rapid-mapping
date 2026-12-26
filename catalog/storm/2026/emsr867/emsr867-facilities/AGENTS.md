# emsr867-facilities: agent guide

EMSR867, Tropical Cyclone GEZANI-26 in Madagascar (Madagascar), activated 2026-02-11. AOIs: 01 Toamasina.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR867_AOI01_GRA_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 4
- `product_type`: `GRA` 4
- `notation`: `Not Applicable` 4
- `det_method`: `Photo-interpretation` 4
- `damage_gra`: `Possibly damaged` 4
- `obj_type`: `24-Other Civil Engineering Works` 4
- `info`: `2411-Sports grounds` 3; `2412-Other sport and recreation constructions` 1
- `dmg_src_name`: `Legion` 4
- `or_src_name`: `Open Street Map` 4

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr867/emsr867-facilities/emsr867-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR867](../README.md).
- AOI outlines: `aoi_number` joins [emsr867-analysis-extent](../emsr867-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
