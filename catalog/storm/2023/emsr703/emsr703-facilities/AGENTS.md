# emsr703-facilities: agent guide

EMSR703, Tropical cyclone OTIS-23 in Acapulco, Mexico (Mexico), activated 2023-10-26. AOIs: 02 Acapulco Inland.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR703_AOI02_GRA_MONIT01_v2.zip`, `EMSR703_AOI02_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 64
- `product_type`: `GRA` 64
- `notation`: `Not Applicable` 64
- `det_method`: `Photo-interpretation` 40; `Not Applicable` 24
- `damage_gra`: `Possibly damaged` 41; `Damaged` 12; `Destroyed` 11
- `obj_type`: `24-Other Civil Engineering Works` 60; `23-Complex Constructions on Industrial Sites` 2; `215-Harbours, waterways, dams and other waterworks` 2
- `info`: `2412-Other sport and recreation constructions` 31; `2411-Sports grounds` 28; `2302-Power plant constructions` 2; `21512-Settling Basin` 2; `241-Sport and recreation constructions` 1
- `dmg_src_name`: `Pleiades Neo` 39; `<null>` 25
- `or_src_name`: `Open Street Map` 62; `ESRI World Imagery` 2

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2023/emsr703/emsr703-facilities/emsr703-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR703](../README.md).
- AOI outlines: `aoi_number` joins [emsr703-analysis-extent](../emsr703-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
