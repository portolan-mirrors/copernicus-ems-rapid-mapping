# emsr857-facilities: agent guide

EMSR857, Flood in  Mozambique and South Africa (Mozambique, South Africa), activated 2026-01-17. AOIs: 17 Senteeko Dam.

Layers `facilitiesP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR857_AOI17_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesP` 1
- `product_type`: `GRA` 1
- `notation`: `Not Applicable` 1
- `det_method`: `Photo-interpretation` 1
- `damage_gra`: `Damaged` 1
- `obj_type`: `215-Harbours, waterways, dams and other waterworks` 1
- `info`: `2152-Dams` 1
- `dmg_src_name`: `Pleiades Neo` 1
- `or_src_name`: `WorldView-3` 1

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr857/emsr857-facilities/emsr857-facilities.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR857](../README.md).
- AOI outlines: `aoi_number` joins [emsr857-analysis-extent](../emsr857-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
