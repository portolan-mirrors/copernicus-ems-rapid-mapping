# emsr940-analysis-extent: agent guide

EMSR940, Flood in Maldives (Maldives), activated 2026-12-12. AOIs: 02 Fonadhoo.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR940_AOI02_DEL_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 2; `areaOfInterestA` 1
- `product_type`: `DEL` 3
- `obj_type`: `Image Footprint` 2; `<null>` 1
- `or_src_name`: `<null>` 1; `ESRI World Imagery` 1; `Sentinel-2` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr940/emsr940-analysis-extent/emsr940-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR940](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR940' selects this activation's. Not in it: `imageFootprintA`.
