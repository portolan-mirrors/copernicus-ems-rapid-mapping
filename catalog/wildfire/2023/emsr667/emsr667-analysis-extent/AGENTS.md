# emsr667-analysis-extent: agent guide

EMSR667, Wildfire in Caceres, Spain (Spain), activated 2023-05-19. AOIs: 01 Pinofranqueado.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR667_AOI01_DEL_PRODUCT_v2.zip`, `EMSR667_AOI01_GRA_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 16; `areaOfInterestA` 2
- `product_type`: `GRA` 14; `DEL` 4
- `obj_type`: `Not Analysed` 10; `Image Footprint` 6; `<null>` 2
- `or_src_name`: `<null>` 12; `Sentinel-2` 4; `SPOT-6-7` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr667/emsr667-analysis-extent/emsr667-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR667](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR667' selects this activation's. Not in it: `imageFootprintA`.
