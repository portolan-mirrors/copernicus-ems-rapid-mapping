# emsr721-analysis-extent: agent guide

EMSR721, Flood in Lombardy, Italy (Italy), activated 2024-05-16. AOIs: 01 Gorgonzola.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR721_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 47; `areaOfInterestA` 1
- `product_type`: `GRA` 48
- `obj_type`: `Not Analysed` 44; `Image Footprint` 3; `<null>` 1
- `or_src_name`: `GeoEye-1` 31; `Pleiades-1A-1B` 15; `<null>` 1; `SPOT-6-7` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr721/emsr721-analysis-extent/emsr721-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR721](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR721' selects this activation's. Not in it: `imageFootprintA`.
