# emsr755-analysis-extent: agent guide

EMSR755, Flood in Brandenbourg, Germany (Germany), activated 2024-09-13. AOIs: 01 Guben.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR755_AOI01_DEL_MONIT01_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 2; `areaOfInterestA` 1
- `product_type`: `DEL` 3
- `obj_type`: `Image Footprint` 2; `<null>` 1
- `or_src_name`: `COSMO-SkyMed` 1; `<null>` 1; `ESRI World Imagery` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr755/emsr755-analysis-extent/emsr755-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR755](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR755' selects this activation's. Not in it: `imageFootprintA`.
