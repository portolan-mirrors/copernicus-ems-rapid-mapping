# emsr881-facilities: agent guide

EMSR881, Forest fire in Huelva, Spain (Spain), activated 2026-06-10. AOIs: 01 Gibraleon.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR881_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 2
- `product_type`: `GRA` 2
- `notation`: `Not Applicable` 2
- `det_method`: `Photo-interpretation` 2
- `damage_gra`: `Possibly damaged` 2
- `obj_type`: `23-Complex Constructions on Industrial Sites` 2
- `info`: `2301-Constructions for mining or extraction` 2
- `dmg_src_name`: `Legion` 2
- `or_src_name`: `Open Street Map` 2

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr881/emsr881-facilities/emsr881-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR881](../README.md).
- AOI outlines: `aoi_number` joins [emsr881-analysis-extent](../emsr881-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
