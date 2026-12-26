# emsr771-analysis-extent: agent guide

EMSR771, Flood in Emilia- Romagna, Italy (Italy), activated 2024-10-20. AOIs: 01 Budrio-Molinella, 04 Idice, 05 Cento, 06 Reggio Emilia, 07 Modena, 08 Colorno.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR771_AOI01_DEL_MONIT01_v1.zip`, `EMSR771_AOI01_DEL_MONIT02_v1.zip`, `EMSR771_AOI01_DEL_MONIT03_v2.zip`, `EMSR771_AOI01_DEL_PRODUCT_v2.zip`, `EMSR771_AOI04_DEL_PRODUCT_v1.zip`, `EMSR771_AOI05_DEL_PRODUCT_v2.zip`, `EMSR771_AOI06_DEL_MONIT01_v1.zip`, `EMSR771_AOI06_DEL_MONIT02_v1.zip`, `EMSR771_AOI06_DEL_MONIT03_v1.zip`, `EMSR771_AOI06_DEL_PRODUCT_v1.zip`, `EMSR771_AOI07_DEL_PRODUCT_v1.zip`, `EMSR771_AOI08_DEL_MONIT01_v1.zip`, `EMSR771_AOI08_DEL_MONIT02_v2.zip`, `EMSR771_AOI08_DEL_MONIT03_v1.zip`, `EMSR771_AOI08_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 42; `areaOfInterestA` 15
- `product_type`: `DEL` 57
- `obj_type`: `Image Footprint` 33; `<null>` 15; `Not Analysed - No data` 9
- `or_src_name`: `Sentinel-2` 15; `<null>` 15; `COSMO-SkyMed` 10; `Sentinel-1` 7; `COSMO-SkyMed Second Generation` 5; `Not Applicable` 4; `PAZ-1` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr771/emsr771-analysis-extent/emsr771-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR771](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR771' selects this activation's. Not in it: `imageFootprintA`.
