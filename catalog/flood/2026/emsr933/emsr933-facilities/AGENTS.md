# emsr933-facilities: agent guide

EMSR933, Flood in Crete, Greece (Greece), activated 2026-10-04. AOIs: 03 Tzermiado.

Layers `facilitiesA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR933_AOI03_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `facilitiesA` 2
- `product_type`: `GRA` 2
- `notation`: `Not Applicable` 2
- `det_method`: `Photo-interpretation` 2
- `damage_gra`: `Possibly damaged` 2
- `obj_type`: `23-Complex Constructions on Industrial Sites` 2
- `info`: `23022-Power plant constructions Solar` 2
- `dmg_src_name`: `Legion` 2
- `or_src_name`: `Legion` 2

`damage_gra` = `Possibly damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr933/emsr933-facilities/emsr933-facilities.parquet')
WHERE "damage_gra" = 'Possibly damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR933](../README.md).
- AOI outlines: `aoi_number` joins [emsr933-analysis-extent](../emsr933-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
