# emsr882-transportation: agent guide

EMSR882, Earthquake in the southern Philippines (Philippines), activated 2026-06-11. AOIs: 01 Maasim, 02 Kiamba, 03 Calumpang.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR882_AOI01_GRA_PRODUCT_v1.zip`, `EMSR882_AOI02_GRA_PRODUCT_v1.zip`, `EMSR882_AOI03_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 3,068
- `product_type`: `GRA` 3,068
- `notation`: `Not Applicable` 3,068
- `det_method`: `Photo-interpretation` 3,003; `Not Applicable` 65
- `damage_gra`: `No visible damage` 3,003; `Not Analysed` 65
- `obj_type`: `211-Highways, Streets and Roads` 3,068
- `info`: `21122-Local Road` 2,818; `21124-Cart Track` 214; `21120-Primary Road` 35; `21121-Secondary Road` 1
- `dmg_src_name`: `Legion` 2,911; `WorldView-3` 92; `Not Applicable` 65
- `or_src_name`: `Open Street Map` 3,054; `Pleiades Neo` 14

`damage_gra` = `No visible damage` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr882/emsr882-transportation/emsr882-transportation.parquet')
WHERE "damage_gra" = 'No visible damage'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR882](../README.md).
- AOI outlines: `aoi_number` joins [emsr882-analysis-extent](../emsr882-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
