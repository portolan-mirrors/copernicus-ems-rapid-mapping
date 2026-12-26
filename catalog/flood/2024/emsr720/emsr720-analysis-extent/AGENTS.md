# emsr720-analysis-extent: agent guide

EMSR720, Flood in Rio Grande Do Sul State, Brazil (Brazil), activated 2024-05-03. AOIs: 01 Guapore, 02 Encantado, 03 Roca Sales, 04 Das Antas Dam, 05 Santa Tereza.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR720_AOI01_DEL_MONIT01_v1.zip`, `EMSR720_AOI01_DEL_PRODUCT_v1.zip`, `EMSR720_AOI01_GRA_MONIT01_v1.zip`, `EMSR720_AOI01_GRA_PRODUCT_v1.zip`, `EMSR720_AOI02_DEL_MONIT01_v1.zip`, `EMSR720_AOI02_DEL_PRODUCT_v1.zip`, `EMSR720_AOI02_GRA_PRODUCT_v1.zip`, `EMSR720_AOI03_DEL_PRODUCT_v1.zip`, `EMSR720_AOI03_GRA_PRODUCT_v1.zip`, `EMSR720_AOI04_GRA_MONIT01_v1.zip`, `EMSR720_AOI04_GRA_PRODUCT_v1.zip`, `EMSR720_AOI05_DEL_MONIT01_v1.zip`, `EMSR720_AOI05_DEL_PRODUCT_v1.zip`, `EMSR720_AOI05_GRA_MONIT01_v3.zip`, `EMSR720_AOI05_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 68; `areaOfInterestA` 15
- `product_type`: `GRA` 61; `DEL` 22
- `obj_type`: `Not Analysed` 32; `Image Footprint` 30; `<null>` 15; `Not Analysed - No data` 6
- `or_src_name`: `WorldView-3` 33; `<null>` 15; `ESRI World Imagery` 14; `Pleiades Neo` 7; `GeoEye-1` 4; `RADARSAT-2` 3; `PAZ-1` 3; `COSMO-SkyMed Second Generation` 2; `Not Applicable` 1; `Sentinel-2` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr720/emsr720-analysis-extent/emsr720-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR720](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR720' selects this activation's. Not in it: `imageFootprintA`.
