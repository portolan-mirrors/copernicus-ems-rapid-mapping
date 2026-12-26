# emsr764-facilities: agent guide

EMSR764, Flood in Lower Austria, Austria (Austria), activated 2024-09-22. AOIs: 01 Mank, 02 Lilienfeld.

Layers `facilitiesA`, `facilitiesL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR764_AOI01_GRA_PRODUCT_v1.zip`, `EMSR764_AOI02_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 21; `facilitiesL` 1
- `product_type`: `GRA` 22
- `notation`: `Not Applicable` 22
- `det_method`: `Photo-interpretation` 22
- `damage_gra`: `Possibly damaged` 11; `Damaged` 10; `Destroyed` 1
- `obj_type`: `24-Other Civil Engineering Works` 21; `215-Harbours, waterways, dams and other waterworks` 1
- `info`: `2411-Sports grounds` 12; `2412-Other sport and recreation constructions` 9; `2152-Dams` 1
- `dmg_src_name`: `WorldView-3` 22
- `or_src_name`: `Open Street Map` 22

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr764/emsr764-facilities/emsr764-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR764](../README.md).
- AOI outlines: `aoi_number` joins [emsr764-analysis-extent](../emsr764-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
