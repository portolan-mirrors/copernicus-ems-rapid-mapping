# emsr810-facilities: agent guide

EMSR810, Wildfire in Saxony, Germany (Germany), activated 2025-07-03. AOIs: 01 Zeithain.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR810_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 1
- `product_type`: `GRA` 1
- `notation`: `Not Applicable` 1
- `det_method`: `Photo-interpretation` 1
- `damage_gra`: `Possibly damaged` 1
- `obj_type`: `24-Other Civil Engineering Works` 1
- `info`: `2420-Dump site` 1
- `dmg_src_name`: `Pleiades-1A-1B` 1
- `or_src_name`: `Open Street Map` 1

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr810/emsr810-facilities/emsr810-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR810](../README.md).
- AOI outlines: `aoi_number` joins [emsr810-analysis-extent](../emsr810-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
