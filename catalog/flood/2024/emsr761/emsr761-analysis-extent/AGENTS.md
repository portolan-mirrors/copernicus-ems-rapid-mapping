# emsr761-analysis-extent: agent guide

EMSR761, Flood in Dresden, Germany (Germany), activated 2024-09-18. AOIs: 01 Dresden.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR761_AOI01_DEL_MONIT01_v1.zip`, `EMSR761_AOI01_DEL_MONIT02_v1.zip`, `EMSR761_AOI01_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 7; `areaOfInterestA` 3
- `product_type`: `DEL` 10
- `obj_type`: `Image Footprint` 6; `<null>` 3; `Not Analysed - No data` 1
- `or_src_name`: `<null>` 3; `PAZ-1` 2; `ESRI World Imagery` 2; `Sentinel-2` 1; `WorldView-2` 1; `COSMO-SkyMed Second Generation` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr761/emsr761-analysis-extent/emsr761-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR761](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR761' selects this activation's. Not in it: `imageFootprintA`.
