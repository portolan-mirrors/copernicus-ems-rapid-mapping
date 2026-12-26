# emsr733-facilities: agent guide

EMSR733, Wildfire in Attica, Greece (Greece), activated 2024-07-01. AOIs: 02 Stamata.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR733_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 1
- `product_type`: `GRA` 1
- `notation`: `Not Applicable` 1
- `det_method`: `Photo-interpretation` 1
- `damage_gra`: `Possibly damaged` 1
- `obj_type`: `24-Other Civil Engineering Works` 1
- `info`: `2411-Sports grounds` 1
- `dmg_src_name`: `WorldView-3` 1
- `or_src_name`: `Open Street Map` 1

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr733/emsr733-facilities/emsr733-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR733](../README.md).
- AOI outlines: `aoi_number` joins [emsr733-analysis-extent](../emsr733-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
