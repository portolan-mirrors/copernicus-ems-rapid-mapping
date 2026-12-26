# emsr750-facilities: agent guide

EMSR750, Flood in Sudan (Sudan), activated 2024-08-27. AOIs: 01 Arbaat Dam.

Layers `facilitiesL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR750_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesL` 3
- `product_type`: `GRA` 3
- `notation`: `Not Applicable` 3
- `det_method`: `Photo-interpretation` 3
- `damage_gra`: `Destroyed` 2; `Possibly damaged` 1
- `obj_type`: `215-Harbours, waterways, dams and other waterworks` 3
- `info`: `2152-Dams` 3
- `dmg_src_name`: `Pleiades-1A-1B` 3
- `or_src_name`: `WorldView-3` 2; `Open Street Map` 1

`damage_gra` = `Destroyed` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr750/emsr750-facilities/emsr750-facilities.parquet')
WHERE "damage_gra" = 'Destroyed'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR750](../README.md).
- AOI outlines: `aoi_number` joins [emsr750-analysis-extent](../emsr750-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
