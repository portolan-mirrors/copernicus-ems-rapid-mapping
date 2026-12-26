# emsr713-analysis-extent: agent guide

EMSR713, Flood in Saarland region,  Germany (Germany), activated 2024-01-03. AOIs: 01 Prims River.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR713_AOI01_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 2; `areaOfInterestA` 1
- `product_type`: `DEL` 3
- `obj_type`: `Image Footprint` 2; `<null>` 1
- `or_src_name`: `Sentinel-2` 1; `Sentinel-1` 1; `<null>` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr713/emsr713-analysis-extent/emsr713-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR713](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR713' selects this activation's. Not in it: `imageFootprintA`.
