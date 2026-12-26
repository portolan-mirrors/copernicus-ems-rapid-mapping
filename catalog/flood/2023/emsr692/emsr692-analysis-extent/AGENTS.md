# emsr692-analysis-extent: agent guide

EMSR692, Flood in Greece (Greece), activated 2023-09-05. AOIs: 01 Magnesia, 02 Palamas, 03 Larissa, 04 Stefanovikio, 05 Karditsa, 06 Keramidi, 07 Kalamaki.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR692_AOI01_DEL_MONIT01_v3.zip`, `EMSR692_AOI01_DEL_MONIT02_v4.zip`, `EMSR692_AOI01_DEL_MONIT03_v3.zip`, `EMSR692_AOI02_DEL_MONIT01_v3.zip`, `EMSR692_AOI02_DEL_MONIT02_v2.zip`, `EMSR692_AOI02_DEL_MONIT03_v3.zip`, `EMSR692_AOI02_DEL_MONIT04_v2.zip`, `EMSR692_AOI02_DEL_MONIT05_v2.zip`, `EMSR692_AOI02_DEL_PRODUCT_v2.zip`, `EMSR692_AOI03_DEL_MONIT01_v3.zip`, `EMSR692_AOI03_DEL_MONIT02_v2.zip`, `EMSR692_AOI03_DEL_MONIT03_v2.zip`, `EMSR692_AOI03_DEL_MONIT04_v2.zip`, `EMSR692_AOI03_DEL_MONIT05_v2.zip`, `EMSR692_AOI03_DEL_PRODUCT_v3.zip`, `EMSR692_AOI04_DEL_MONIT01_v3.zip`, `EMSR692_AOI04_DEL_MONIT02_v2.zip`, `EMSR692_AOI04_DEL_MONIT03_v3.zip`, `EMSR692_AOI04_DEL_MONIT04_v2.zip`, `EMSR692_AOI04_DEL_PRODUCT_v2.zip`, `EMSR692_AOI05_DEL_MONIT01_v2.zip`, `EMSR692_AOI05_DEL_MONIT02_v3.zip`, `EMSR692_AOI05_DEL_MONIT03_v3.zip`, `EMSR692_AOI05_DEL_MONIT04_v2.zip`, `EMSR692_AOI05_DEL_MONIT05_v2.zip`, `EMSR692_AOI05_DEL_PRODUCT_v2.zip`, `EMSR692_AOI06_DEL_MONIT01_v3.zip`, `EMSR692_AOI07_DEL_MONIT01_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 1,385; `areaOfInterestA` 28
- `product_type`: `DEL` 1,413
- `obj_type`: `Not Analysed` 1,309; `Image Footprint` 58; `<null>` 28; `Not Analysed - No data` 18
- `or_src_name`: `WorldView-2` 478; `WorldView-3` 443; `SPOT-6-7` 245; `GeoEye-1` 176; `Sentinel-2` 37; `<null>` 28; `Sentinel-1` 4; `Not Applicable` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr692/emsr692-analysis-extent/emsr692-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR692](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR692' selects this activation's. Not in it: `imageFootprintA`.
