# emsr672-facilities: agent guide

EMSR672, Wildfire in Attica, Greece (Greece), activated 2023-07-17. AOIs: 01 Kouvaras.

Layers `facilitiesL`, `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR672_AOI01_GRA_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `facilitiesL` 9; `facilitiesA` 2
- `product_type`: `GRA` 11
- `notation`: `Not Applicable` 11
- `det_method`: `Photo-interpretation` 11
- `damage_gra`: `Possibly damaged` 11
- `obj_type`: `22-Pipelines, Communication and Electricity Lines` 9; `23-Complex Constructions on Industrial Sites` 2
- `info`: `2214-Long-distance electricity lines` 9; `2302-Power plant constructions` 2
- `dmg_src_name`: `Pleiades-1A-1B` 11
- `or_src_name`: `Open Street Map` 11

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr672/emsr672-facilities/emsr672-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR672](../README.md).
- AOI outlines: `aoi_number` joins [emsr672-analysis-extent](../emsr672-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
