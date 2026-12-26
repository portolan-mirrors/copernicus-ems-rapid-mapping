# emsr868-analysis-extent: agent guide

EMSR868, Flood in Evros River basin, Greece (Greece), activated 2026-02-20. AOIs: 01 Orestiada, 02 Feres.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR868_AOI01_DEL_MONIT02_v1.zip`, `EMSR868_AOI01_DEL_MONIT03_v1.zip`, `EMSR868_AOI01_DEL_MONIT04_v1.zip`, `EMSR868_AOI01_DEL_PRODUCT_v1.zip`, `EMSR868_AOI02_DEL_MONIT01_v2.zip`, `EMSR868_AOI02_DEL_MONIT02_v1.zip`, `EMSR868_AOI02_DEL_MONIT03_v1.zip`, `EMSR868_AOI02_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 16; `areaOfInterestA` 8
- `product_type`: `DEL` 24
- `obj_type`: `Image Footprint` 16; `<null>` 8
- `or_src_name`: `ESRI World Imagery` 8; `<null>` 8; `Sentinel-1` 3; `ICEYE` 2; `COSMO-SkyMed Second Generation` 2; `TerraSAR-X` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr868/emsr868-analysis-extent/emsr868-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR868](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR868' selects this activation's. Not in it: `imageFootprintA`.
