# emsr855-analysis-extent: agent guide

EMSR855, Flood in  Italy (Italy), activated 2026-01-06. AOIs: 01 Aniene River.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR855_AOI01_DEL_MONIT01_v1.zip`, `EMSR855_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 4; `areaOfInterestA` 2
- `product_type`: `DEL` 6
- `obj_type`: `Image Footprint` 4; `<null>` 2
- `or_src_name`: `Sentinel-1` 2; `<null>` 2; `ESRI World Imagery` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr855/emsr855-analysis-extent/emsr855-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR855](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR855' selects this activation's. Not in it: `imageFootprintA`.
