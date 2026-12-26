# emsr863-analysis-extent: agent guide

EMSR863, Tropical Cyclone FYTIA in  Madagascar (Madagascar), activated 2026-02-02. AOIs: 02 Manakambahiny, 03 Amboditavolo, 20 Ambato Boeny.

Layers `imageFootprintA`, `areaOfInterestA`, `notAnalysedA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR863_AOI02_GRA_PRODUCT_v1.zip`, `EMSR863_AOI03_GRA_PRODUCT_v1.zip`, `EMSR863_AOI20_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 6; `areaOfInterestA` 3; `notAnalysedA` 1
- `product_type`: `GRA` 10
- `obj_type`: `Image Footprint` 6; `<null>` 3; `Not Analysed` 1
- `or_src_name`: `Legion` 4; `ESRI World Imagery` 3; `<null>` 3

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr863/emsr863-analysis-extent/emsr863-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR863](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR863' selects this activation's. Not in it: `imageFootprintA`, `notAnalysedA`.
