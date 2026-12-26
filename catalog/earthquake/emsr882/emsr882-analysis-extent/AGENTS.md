# emsr882-analysis-extent: agent guide

EMSR882, Earthquake in the southern Philippines (Philippines), activated 2026-06-11. AOIs: 01 Maasim, 02 Kiamba, 03 Calumpang.

Layers `imageFootprintA`, `areaOfInterestA`, `notAnalysedA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR882_AOI01_GRA_PRODUCT_v1.zip`, `EMSR882_AOI02_GRA_PRODUCT_v1.zip`, `EMSR882_AOI03_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 7; `areaOfInterestA` 3; `notAnalysedA` 1
- `product_type`: `GRA` 11
- `obj_type`: `Image Footprint` 6; `<null>` 3; `Not Analysed` 1; `Not Analysed - No data` 1
- `or_src_name`: `Legion` 4; `<null>` 3; `Pleiades Neo` 2; `ESRI World Imagery` 1; `WorldView-3` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr882/emsr882-analysis-extent/emsr882-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR882](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../combined/areas-of-interest/README.md); `activation` = 'EMSR882' selects this activation's. Not in it: `imageFootprintA`, `notAnalysedA`.
