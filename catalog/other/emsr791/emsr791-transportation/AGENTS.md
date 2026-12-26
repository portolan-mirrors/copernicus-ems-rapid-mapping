# emsr791-transportation: agent guide

EMSR791, Snowfall impact in Guria, Georgia (Georgia), activated 2025-02-27. AOIs: 01 Sakavia, 02 Dzimiti, 03 Okroskedi, 04 Ozurgeti, 05 Lanchkhuti, 06 Chokhatauri.

Layers `transportationL` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR791_AOI01_GRA_PRODUCT_v1.zip`, `EMSR791_AOI02_GRA_PRODUCT_v1.zip`, `EMSR791_AOI03_GRA_PRODUCT_v1.zip`, `EMSR791_AOI04_GRA_PRODUCT_v2.zip`, `EMSR791_AOI05_GRA_PRODUCT_v1.zip`, `EMSR791_AOI06_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `transportationL` 4,421
- `product_type`: `GRA` 4,421
- `notation`: `Not Applicable` 4,421
- `det_method`: `Photo-interpretation` 3,854; `Not Applicable` 567
- `damage_gra`: `Damaged` 1,728; `No visible damage` 1,460; `Destroyed` 981; `Possibly damaged` 251; `Not Analysed` 1
- `obj_type`: `211-Highways, Streets and Roads` 4,372; `212-Railways` 49
- `info`: `21122-Local Road` 2,626; `21124-Cart Track` 1,029; `21120-Primary Road` 582; `21121-Secondary Road` 80; `2111-Highways` 53; `2121-Long-distance railways` 49; `997-Not Applicable` 2
- `dmg_src_name`: `Pleiades-1A-1B` 2,654; `GeoEye-1` 1,767
- `or_src_name`: `Open Street Map` 4,419; `GeoEye-1` 2

`damage_gra` = `Damaged` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/other/emsr791/emsr791-transportation/emsr791-transportation.parquet')
WHERE "damage_gra" = 'Damaged'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR791](../README.md).
- AOI outlines: `aoi_number` joins [emsr791-analysis-extent](../emsr791-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
