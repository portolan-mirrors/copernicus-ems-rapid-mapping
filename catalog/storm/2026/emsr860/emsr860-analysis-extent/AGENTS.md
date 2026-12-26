# emsr860-analysis-extent: agent guide

EMSR860, Storm in Leinster Province, Ireland (Ireland), activated 2026-01-27. AOIs: 02 County Kilkenny.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR860_AOI02_DEL_MONIT01_v1.zip`, `EMSR860_AOI02_DEL_MONIT02_v1.zip`, `EMSR860_AOI02_DEL_MONIT03_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 6; `areaOfInterestA` 3
- `product_type`: `DEL` 9
- `obj_type`: `Image Footprint` 6; `<null>` 3
- `or_src_name`: `<null>` 3; `Sentinel-2` 3; `Sentinel-1` 2; `TerraSAR-X` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2026/emsr860/emsr860-analysis-extent/emsr860-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR860](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR860' selects this activation's. Not in it: `imageFootprintA`.
