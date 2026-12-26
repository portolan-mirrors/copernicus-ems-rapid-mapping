# emsr795-facilities: agent guide

EMSR795, Flood in Italy (Italy), activated 2025-03-14. AOIs: 02 Sesto Fiorentino.

Layers `facilitiesL`, `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR795_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesL` 40; `facilitiesA` 11
- `product_type`: `GRA` 51
- `notation`: `Not Applicable` 51
- `det_method`: `Photo-interpretation` 51
- `damage_gra`: `Possibly damaged` 45; `Damaged` 6
- `obj_type`: `22-Pipelines, Communication and Electricity Lines` 40; `24-Other Civil Engineering Works` 8; `23-Complex Constructions on Industrial Sites` 3
- `info`: `2214-Long-distance electricity lines` 40; `2412-Other sport and recreation constructions` 7; `2302-Power plant constructions` 2; `2301-Constructions for mining or extraction` 1; `2420-Dump site` 1
- `dmg_src_name`: `Pleiades-1A-1B` 51
- `or_src_name`: `Open Street Map` 51

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr795/emsr795-facilities/emsr795-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR795](../README.md).
- AOI outlines: `aoi_number` joins [emsr795-analysis-extent](../emsr795-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
