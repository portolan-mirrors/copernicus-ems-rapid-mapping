# emsr763-analysis-extent: agent guide

EMSR763, Flood in Germany (Germany), activated 2024-09-20. AOIs: 01 BRANDENBURG.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR763_AOI01_DEL_MONIT01_v1.zip`, `EMSR763_AOI01_DEL_MONIT02_v1.zip`, `EMSR763_AOI01_DEL_MONIT03_v1.zip`, `EMSR763_AOI01_DEL_MONIT04_v1.zip`, `EMSR763_AOI01_DEL_MONIT06_v1.zip`, `EMSR763_AOI01_DEL_MONIT07_v1.zip`, `EMSR763_AOI01_DEL_MONIT08_v1.zip`, `EMSR763_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 19; `areaOfInterestA` 8
- `product_type`: `DEL` 27
- `obj_type`: `Image Footprint` 16; `<null>` 8; `Not Analysed - No data` 2; `Not Analysed` 1
- `or_src_name`: `Sentinel-2` 8; `<null>` 8; `PAZ-1` 3; `COSMO-SkyMed Second Generation` 3; `Sentinel-1` 3; `Not Applicable` 1; `COSMO-SkyMed` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr763/emsr763-analysis-extent/emsr763-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR763](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR763' selects this activation's. Not in it: `imageFootprintA`.
