# emsr662-analysis-extent: agent guide

EMSR662, Flood in Uganda (Uganda), activated 2023-05-15. AOIs: 01 Nkozi.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR662_AOI01_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 60; `areaOfInterestA` 1
- `product_type`: `DEL` 61
- `obj_type`: `Not Analysed` 58; `Image Footprint` 2; `<null>` 1
- `or_src_name`: `Sentinel-2` 60; `<null>` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr662/emsr662-analysis-extent/emsr662-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR662](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR662' selects this activation's. Not in it: `imageFootprintA`.
