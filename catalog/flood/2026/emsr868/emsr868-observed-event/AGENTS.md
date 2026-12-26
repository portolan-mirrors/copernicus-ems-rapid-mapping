# emsr868-observed-event: agent guide

EMSR868, Flood in Evros River basin, Greece (Greece), activated 2026-02-20. AOIs: 01 Orestiada, 02 Feres.

Layers `floodDepthA`, `modelledEventA`, `maximumFloodExtentA`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR868_AOI01_DEL_MONIT02_v1.zip`, `EMSR868_AOI01_DEL_MONIT03_v1.zip`, `EMSR868_AOI01_DEL_MONIT04_v1.zip`, `EMSR868_AOI01_DEL_PRODUCT_v1.zip`, `EMSR868_AOI02_DEL_MONIT01_v2.zip`, `EMSR868_AOI02_DEL_MONIT02_v1.zip`, `EMSR868_AOI02_DEL_MONIT03_v1.zip`, `EMSR868_AOI02_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 9,916; `modelledEventA` 4,122; `maximumFloodExtentA` 3,664; `observedEventA` 1,919
- `product_type`: `DEL` 19,621
- `event_type`: `<null>` 9,916; `5-Flood` 9,705
- `obj_desc`: `Estimated Flood Depth` 9,916; `Riverine flood` 9,705
- `notation`: `<null>` 9,916; `Flooded area` 6,041; `Maximum flood extent` 3,664
- `det_method`: `Modelling` 17,119; `Semi-automatic extraction` 2,502
- `dmg_src_name`: `Not Applicable` 17,702; `Sentinel-1` 1,001; `ICEYE` 483; `TerraSAR-X` 236; `COSMO-SkyMed Second Generation` 199
- `value`: `<null>` 9,705; `Below 0.50` 4,850; `0.50 to 1.00` 2,328; `1.00 to 2.00` 1,447; `2.00 to 4.00` 1,205; `Above 4.00` 86

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr868/emsr868-observed-event/emsr868-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR868](../README.md).
- AOI outlines: `aoi_number` joins [emsr868-analysis-extent](../emsr868-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR868' selects these rows.
