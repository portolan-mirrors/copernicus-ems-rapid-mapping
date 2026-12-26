# emsr791-analysis-extent: agent guide

EMSR791, Snowfall impact in Guria, Georgia (Georgia), activated 2025-02-27. AOIs: 01 Sakavia, 02 Dzimiti, 03 Okroskedi, 04 Ozurgeti, 05 Lanchkhuti, 06 Chokhatauri.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR791_AOI01_GRA_PRODUCT_v1.zip`, `EMSR791_AOI02_GRA_PRODUCT_v1.zip`, `EMSR791_AOI03_GRA_PRODUCT_v1.zip`, `EMSR791_AOI04_GRA_PRODUCT_v2.zip`, `EMSR791_AOI05_GRA_PRODUCT_v1.zip`, `EMSR791_AOI06_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 14; `areaOfInterestA` 6
- `product_type`: `GRA` 20
- `obj_type`: `Image Footprint` 14; `<null>` 6
- `or_src_name`: `Pleiades-1A-1B` 12; `<null>` 6; `GeoEye-1` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/other/emsr791/emsr791-analysis-extent/emsr791-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR791](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../combined/areas-of-interest/README.md); `activation` = 'EMSR791' selects this activation's. Not in it: `imageFootprintA`.
