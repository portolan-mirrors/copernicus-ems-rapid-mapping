# emsr772-analysis-extent: agent guide

EMSR772, Flood in Cameroon (Cameroon), activated 2024-10-25. AOIs: 01 Yagoua, 02 Makari, 03 Waza.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR772_AOI01_DEL_PRODUCT_v2.zip`, `EMSR772_AOI02_DEL_PRODUCT_v1.zip`, `EMSR772_AOI03_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 17; `areaOfInterestA` 3
- `product_type`: `DEL` 20
- `obj_type`: `Not Analysed` 13; `Image Footprint` 4; `<null>` 3
- `or_src_name`: `Sentinel-2` 17; `<null>` 3

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr772/emsr772-analysis-extent/emsr772-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR772](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR772' selects this activation's. Not in it: `imageFootprintA`.
