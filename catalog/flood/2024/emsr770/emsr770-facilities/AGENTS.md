# emsr770-facilities: agent guide

EMSR770, Flood in Bosnia and Herzegovina (Bosnia and Herzegovina), activated 2024-10-04. AOIs: 02 Jablanica, 03 Bakovici.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR770_AOI02_GRA_MONIT02_v2.zip`, `EMSR770_AOI03_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 3
- `product_type`: `GRA` 3
- `notation`: `Not Applicable` 3
- `det_method`: `Photo-interpretation` 3
- `damage_gra`: `Possibly damaged` 2; `Damaged` 1
- `obj_type`: `24-Other Civil Engineering Works` 2; `23-Complex Constructions on Industrial Sites` 1
- `info`: `2420-Dump site` 1; `2301-Constructions for mining or extraction` 1; `2411-Sports grounds` 1
- `dmg_src_name`: `Pleiades-1A-1B` 2; `SPOT-6-7` 1
- `or_src_name`: `Open Street Map` 3

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr770/emsr770-facilities/emsr770-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR770](../README.md).
- AOI outlines: `aoi_number` joins [emsr770-analysis-extent](../emsr770-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
