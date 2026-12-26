# emsr838-transportation: agent guide

EMSR838, Flood in Pakistan (Pakistan), activated 2025-08-29. AOIs: 10 Daggar, 11 Wakeel Abad.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR838_AOI10_GRA_PRODUCT_v1.zip`, `EMSR838_AOI11_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 696
- `product_type`: `GRA` 696
- `notation`: `Not Applicable` 696
- `det_method`: `Photo-interpretation` 573; `Not Applicable` 123
- `damage_gra`: `No visible damage` 448; `Not Analysed` 133; `Possibly damaged` 115
- `obj_type`: `211-Highways, Streets and Roads` 696
- `info`: `21122-Local Road` 463; `21124-Cart Track` 142; `21121-Secondary Road` 87; `21120-Primary Road` 4
- `dmg_src_name`: `Pleiades Neo` 696
- `or_src_name`: `Open Street Map` 539; `Pleiades Neo` 157

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr838/emsr838-transportation/emsr838-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR838](../README.md).
- AOI outlines: `aoi_number` joins [emsr838-analysis-extent](../emsr838-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
