# emsr709-analysis-extent: agent guide

EMSR709, Wildfires in Bolivia (Bolivia), activated 2023-11-21. AOIs: 01 Pilón Lajas.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR709_AOI01_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 721; `areaOfInterestA` 1
- `product_type`: `DEL` 722
- `obj_type`: `Not Analysed` 717; `Image Footprint` 2; `Not Analysed - No data` 2; `<null>` 1
- `or_src_name`: `SPOT-6-7` 720; `<null>` 1; `Sentinel-2` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr709/emsr709-analysis-extent/emsr709-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR709](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR709' selects this activation's. Not in it: `imageFootprintA`.
