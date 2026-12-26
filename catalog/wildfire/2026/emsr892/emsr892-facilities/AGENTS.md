# emsr892-facilities: agent guide

EMSR892, Wildfire in Andalusia, Spain (Spain), activated 2026-07-10. AOIs: 01 Los Gallardos.

Layers `facilitiesL`, `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR892_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesL` 15; `facilitiesA` 1
- `product_type`: `GRA` 16
- `notation`: `Not Applicable` 16
- `det_method`: `Photo-interpretation` 16
- `damage_gra`: `Possibly damaged` 16
- `obj_type`: `22-Pipelines, Communication and Electricity Lines` 15; `23-Complex Constructions on Industrial Sites` 1
- `info`: `2214-Long-distance electricity lines` 15; `2301-Constructions for mining or extraction` 1
- `dmg_src_name`: `Legion` 16
- `or_src_name`: `Open Street Map` 16

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr892/emsr892-facilities/emsr892-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR892](../README.md).
- AOI outlines: `aoi_number` joins [emsr892-analysis-extent](../emsr892-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
