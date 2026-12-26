# emsr905-facilities: agent guide

EMSR905, Wildfires in Plana Baixa, Spain (Spain), activated 2026-07-26. AOIs: 01 Artana.

Layers `facilitiesL`, `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR905_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `facilitiesL` 21; `facilitiesA` 7
- `product_type`: `GRA` 28
- `notation`: `Not Applicable` 28
- `det_method`: `Photo-interpretation` 21; `Not Applicable` 7
- `damage_gra`: `Possibly damaged` 28
- `obj_type`: `22-Pipelines, Communication and Electricity Lines` 21; `24-Other Civil Engineering Works` 4; `23-Complex Constructions on Industrial Sites` 3
- `info`: `2224-Local electricity and telecommunication cables` 16; `2214-Long-distance electricity lines` 4; `2301-Constructions for mining or extraction` 3; `2411-Sports grounds` 2; `2412-Other sport and recreation constructions` 1; `2420-Dump site` 1; `221-Long-distance pipelines, communication and electricity lines` 1
- `dmg_src_name`: `Legion` 28
- `or_src_name`: `Open Street Map` 28

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr905/emsr905-facilities/emsr905-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR905](../README.md).
- AOI outlines: `aoi_number` joins [emsr905-analysis-extent](../emsr905-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
