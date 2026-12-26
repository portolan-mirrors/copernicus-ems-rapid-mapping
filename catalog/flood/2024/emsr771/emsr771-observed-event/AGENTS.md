# emsr771-observed-event: agent guide

EMSR771, Flood in Emilia- Romagna, Italy (Italy), activated 2024-10-20. AOIs: 01 Budrio-Molinella, 04 Idice, 05 Cento, 06 Reggio Emilia, 07 Modena, 08 Colorno.

Layers `floodDepthA`, `maximumFloodExtentA`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR771_AOI01_DEL_MONIT01_v1.zip`, `EMSR771_AOI01_DEL_MONIT02_v1.zip`, `EMSR771_AOI01_DEL_MONIT03_v2.zip`, `EMSR771_AOI01_DEL_PRODUCT_v2.zip`, `EMSR771_AOI04_DEL_PRODUCT_v1.zip`, `EMSR771_AOI05_DEL_PRODUCT_v2.zip`, `EMSR771_AOI06_DEL_MONIT01_v1.zip`, `EMSR771_AOI06_DEL_MONIT02_v1.zip`, `EMSR771_AOI06_DEL_MONIT03_v1.zip`, `EMSR771_AOI06_DEL_PRODUCT_v1.zip`, `EMSR771_AOI07_DEL_PRODUCT_v1.zip`, `EMSR771_AOI08_DEL_MONIT01_v1.zip`, `EMSR771_AOI08_DEL_MONIT02_v2.zip`, `EMSR771_AOI08_DEL_MONIT03_v1.zip`, `EMSR771_AOI08_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 14,656; `maximumFloodExtentA` 3,567; `observedEventA` 3,177
- `product_type`: `DEL` 21,400
- `event_type`: `<null>` 14,656; `5-Flood` 6,744
- `obj_desc`: `Estimated Flood Depth` 14,656; `Riverine flood` 6,744
- `notation`: `<null>` 14,656; `Maximum flood extent` 3,567; `Flooded area` 3,177
- `det_method`: `Semi-automatic extraction` 21,400
- `dmg_src_name`: `Not Applicable` 18,223; `Sentinel-1` 1,162; `COSMO-SkyMed` 1,086; `COSMO-SkyMed Second Generation` 820; `PAZ-1` 109
- `value`: `<null>` 6,744; `Below 0.50` 5,679; `0.50 - 1.00` 4,892; `1.00 - 2.00` 2,809; `2.00 - 4.00` 831; `4.00 - 6.00` 445

`notation` = `Maximum flood extent` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr771/emsr771-observed-event/emsr771-observed-event.parquet')
WHERE "notation" = 'Maximum flood extent'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR771](../README.md).
- AOI outlines: `aoi_number` joins [emsr771-analysis-extent](../emsr771-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR771' selects these rows.
