# emsr856-facilities: agent guide

EMSR856, Flood in  Albania and Montenegro (Albania, Montenegro), activated 2026-01-09. AOIs: 11 Buna River South, 12 Buna River North, 13 Golubovci.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR856_AOI11_GRA_PRODUCT_v1.zip`, `EMSR856_AOI12_GRA_PRODUCT_v1.zip`, `EMSR856_AOI13_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 8
- `product_type`: `GRA` 8
- `notation`: `Not Applicable` 8
- `det_method`: `Photo-interpretation` 7; `Automatic extraction` 1
- `damage_gra`: `Possibly damaged` 8
- `obj_type`: `24-Other Civil Engineering Works` 5; `23-Complex Constructions on Industrial Sites` 3
- `info`: `2411-Sports grounds` 3; `2301-Constructions for mining or extraction` 3; `2412-Other sport and recreation constructions` 2
- `dmg_src_name`: `WorldView-2` 8
- `or_src_name`: `Open Street Map` 8

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr856/emsr856-facilities/emsr856-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR856](../README.md).
- AOI outlines: `aoi_number` joins [emsr856-analysis-extent](../emsr856-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
