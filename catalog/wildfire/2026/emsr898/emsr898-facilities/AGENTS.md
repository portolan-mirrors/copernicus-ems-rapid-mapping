# emsr898-facilities: agent guide

EMSR898, Wildfire in La Mierla, Spain (Spain), activated 2026-07-20. AOIs: 01 La Mierla, 02 Selas.

Layers `facilitiesL`, `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR898_AOI01_GRA_PRODUCT_v1.zip`, `EMSR898_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesL` 7; `facilitiesA` 3
- `product_type`: `GRA` 10
- `notation`: `Not Applicable` 10
- `det_method`: `Photo-interpretation` 7; `Not Applicable` 3
- `damage_gra`: `Possibly damaged` 10
- `obj_type`: `22-Pipelines, Communication and Electricity Lines` 7; `23-Complex Constructions on Industrial Sites` 2; `24-Other Civil Engineering Works` 1
- `info`: `2214-Long-distance electricity lines` 6; `2301-Constructions for mining or extraction` 2; `2411-Sports grounds` 1; `2224-Local electricity and telecommunication cables` 1
- `dmg_src_name`: `Legion` 10
- `or_src_name`: `Open Street Map` 10

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr898/emsr898-facilities/emsr898-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR898](../README.md).
- AOI outlines: `aoi_number` joins [emsr898-analysis-extent](../emsr898-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
