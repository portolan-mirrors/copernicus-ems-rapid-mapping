# emsr746-facilities: agent guide

EMSR746, Wildfire in Attica region, Greece (Greece), activated 2024-08-12. AOIs: 01 Varnavas.

Layers `facilitiesA`, `facilitiesL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR746_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 35; `facilitiesL` 33
- `product_type`: `GRA` 68
- `notation`: `Not Applicable` 68
- `det_method`: `Photo-interpretation` 68
- `damage_gra`: `Possibly damaged` 63; `Damaged` 5
- `obj_type`: `22-Pipelines, Communication and Electricity Lines` 29; `23-Complex Constructions on Industrial Sites` 24; `24-Other Civil Engineering Works` 9; `215-Harbours, waterways, dams and other waterworks` 6
- `info`: `2214-Long-distance electricity lines` 29; `2301-Constructions for mining or extraction` 12; `2302-Power plant constructions` 8; `2152-Dams` 6; `2412-Other sport and recreation constructions` 5; `2411-Sports grounds` 4; `23022-Power plant constructionsÂ Solar` 4
- `dmg_src_name`: `GeoEye-1` 68
- `or_src_name`: `Open Street Map` 64; `Pleiades-1A-1B` 4

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr746/emsr746-facilities/emsr746-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR746](../README.md).
- AOI outlines: `aoi_number` joins [emsr746-analysis-extent](../emsr746-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
