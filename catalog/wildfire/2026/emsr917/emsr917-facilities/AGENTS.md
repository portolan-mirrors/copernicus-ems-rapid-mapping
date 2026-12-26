# emsr917-facilities: agent guide

EMSR917, Wildfire in Lura National Park, Albania (Albania), activated 2026-08-12. AOIs: 02 Kruje.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR917_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 1
- `product_type`: `GRA` 1
- `notation`: `Not Applicable` 1
- `det_method`: `Photo-interpretation` 1
- `damage_gra`: `Possibly damaged` 1
- `obj_type`: `23-Complex Constructions on Industrial Sites` 1
- `info`: `2301-Constructions for mining or extraction` 1
- `dmg_src_name`: `Legion` 1
- `or_src_name`: `Open Street Map` 1

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr917/emsr917-facilities/emsr917-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR917](../README.md).
- AOI outlines: `aoi_number` joins [emsr917-analysis-extent](../emsr917-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
