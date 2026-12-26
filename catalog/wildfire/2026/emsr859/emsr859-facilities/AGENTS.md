# emsr859-facilities: agent guide

EMSR859, Wildfires in the Biobio and Nuble Regions, Chile (Chile), activated 2026-01-21. AOIs: 02 Chiguaihue, 03 Santa Barbara, 04 Conception.

Layers `facilitiesA`, `facilitiesL`, `facilitiesP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR859_AOI02_GRA_PRODUCT_v3.zip`, `EMSR859_AOI03_GRA_PRODUCT_v1.zip`, `EMSR859_AOI04_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 14; `facilitiesL` 10; `facilitiesP` 2
- `product_type`: `GRA` 26
- `notation`: `Not Applicable` 26
- `det_method`: `Photo-interpretation` 26
- `damage_gra`: `Possibly damaged` 23; `Damaged` 3
- `obj_type`: `24-Other Civil Engineering Works` 15; `22-Pipelines, Communication and Electricity Lines` 9; `23-Complex Constructions on Industrial Sites` 1; `215-Harbours, waterways, dams and other waterworks` 1
- `info`: `2412-Other sport and recreation constructions` 9; `2214-Long-distance electricity lines` 9; `241-Sport and recreation constructions` 2; `242-Other civil engineering works not elsewhere classified` 2; `2421-Aquaculture` 1; `2411-Sports grounds` 1; `2302-Power plant constructions` 1; `2152-Dams` 1
- `dmg_src_name`: `SPOT-6-7` 25; `Pleiades-1A-1B` 1
- `or_src_name`: `Open Street Map` 23; `ESRI World Imagery` 2; `SPOT-6-7` 1

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr859/emsr859-facilities/emsr859-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR859](../README.md).
- AOI outlines: `aoi_number` joins [emsr859-analysis-extent](../emsr859-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
