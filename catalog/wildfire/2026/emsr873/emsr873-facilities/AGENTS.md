# emsr873-facilities: agent guide

EMSR873, Wildfire in Tuscany, Italy (Italy), activated 2026-05-01. AOIs: 01 Pisa.

Layers `facilitiesL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR873_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesL` 65
- `product_type`: `GRA` 65
- `notation`: `Not Applicable` 65
- `det_method`: `Photo-interpretation` 65
- `damage_gra`: `Possibly damaged` 65
- `obj_type`: `22-Pipelines, Communication and Electricity Lines` 65
- `info`: `2214-Long-distance electricity lines` 50; `2224-Local electricity and telecommunication cables` 15
- `dmg_src_name`: `SPOT-6-7` 65
- `or_src_name`: `Open Street Map` 65

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr873/emsr873-facilities/emsr873-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR873](../README.md).
- AOI outlines: `aoi_number` joins [emsr873-analysis-extent](../emsr873-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
