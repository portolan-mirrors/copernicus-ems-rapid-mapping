# emsr660-analysis-extent: agent guide

EMSR660, Forest fire in Ulricehamn region, Sweden (Sweden), activated 2023-05-10. AOIs: 01 Nitta.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR660_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 29; `areaOfInterestA` 1
- `product_type`: `DEL` 30
- `obj_type`: `Not Analysed` 27; `Image Footprint` 2; `<null>` 1
- `or_src_name`: `Pleiades Neo` 28; `Sentinel-2` 1; `<null>` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr660/emsr660-analysis-extent/emsr660-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR660](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR660' selects this activation's. Not in it: `imageFootprintA`.
