# emsr862-analysis-extent: agent guide

EMSR862, Olympic Winter Games in Italy (Italy), activated 2026-01-29. AOIs: 01 Bormio, 02 Tirano, 03 Lecco, 04 Santa Giulia.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR862_AOI01_REF_PRODUCT_v1.zip`, `EMSR862_AOI02_REF_PRODUCT_v2.zip`, `EMSR862_AOI03_REF_PRODUCT_v1.zip`, `EMSR862_AOI04_REF_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 8; `areaOfInterestA` 4
- `product_type`: `REF` 12
- `obj_type`: `Image Footprint` 8; `<null>` 4
- `or_src_name`: `<null>` 4; `Legion` 3; `Pleiades Neo` 3; `WorldView-3` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/other/emsr862/emsr862-analysis-extent/emsr862-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR862](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../combined/areas-of-interest/README.md); `activation` = 'EMSR862' selects this activation's. Not in it: `imageFootprintA`.
