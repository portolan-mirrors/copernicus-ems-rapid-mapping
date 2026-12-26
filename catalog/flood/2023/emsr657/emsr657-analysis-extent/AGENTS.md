# emsr657-analysis-extent: agent guide

EMSR657, Flood in Daugava River valley, Latvia (Latvia), activated 2023-03-31. AOIs: 01 DaugavaRiver.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR657_AOI01_DEL_MONIT01_v1.zip`, `EMSR657_AOI01_DEL_MONIT02_v1.zip`, `EMSR657_AOI01_DEL_MONIT03_v1.zip`, `EMSR657_AOI01_DEL_MONIT04_v1.zip`, `EMSR657_AOI01_DEL_MONIT05_v1.zip`, `EMSR657_AOI01_DEL_MONIT06_v1.zip`, `EMSR657_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 20; `areaOfInterestA` 7
- `product_type`: `DEL` 27
- `obj_type`: `Image Footprint` 20; `<null>` 7
- `or_src_name`: `<null>` 7; `Sentinel-2` 7; `RADARSAT-2` 6; `Sentinel-1` 4; `PAZ-1` 2; `COSMO-SkyMed` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr657/emsr657-analysis-extent/emsr657-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR657](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR657' selects this activation's. Not in it: `imageFootprintA`.
