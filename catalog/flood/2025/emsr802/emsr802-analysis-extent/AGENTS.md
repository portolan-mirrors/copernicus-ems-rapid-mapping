# emsr802-analysis-extent: agent guide

EMSR802, Flood in Romania (Romania), activated 2025-05-28. AOIs: 01 Ghimbav, 02 Lunca Marcusului, 03 Borosneu Mare.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR802_AOI01_DEL_PRODUCT_v1.zip`, `EMSR802_AOI02_DEL_PRODUCT_v1.zip`, `EMSR802_AOI03_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 6; `areaOfInterestA` 3
- `product_type`: `DEL` 9
- `obj_type`: `Image Footprint` 6; `<null>` 3
- `or_src_name`: `Sentinel-1` 3; `<null>` 3; `Sentinel-2` 2; `ESRI World Imagery` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr802/emsr802-analysis-extent/emsr802-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR802](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR802' selects this activation's. Not in it: `imageFootprintA`.
