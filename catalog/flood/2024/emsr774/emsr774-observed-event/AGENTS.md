# emsr774-observed-event: agent guide

EMSR774, Floods in Veracruz, Mexico (Mexico), activated 2024-10-29. AOIs: 01 Tlacotalpan, 02 Minatitlan.

Layers `floodDepthA`, `maximumFloodExtentA`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR774_AOI01_DEL_MONIT01_v1.zip`, `EMSR774_AOI01_DEL_MONIT02_v1.zip`, `EMSR774_AOI01_DEL_MONIT03_v1.zip`, `EMSR774_AOI01_DEL_MONIT04_v1.zip`, `EMSR774_AOI01_DEL_PRODUCT_v1.zip`, `EMSR774_AOI02_DEL_MONIT01_v1.zip`, `EMSR774_AOI02_DEL_MONIT02_v1.zip`, `EMSR774_AOI02_DEL_MONIT03_v1.zip`, `EMSR774_AOI02_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 36,544; `maximumFloodExtentA` 15,535; `observedEventA` 14,425
- `product_type`: `DEL` 66,504
- `event_type`: `<null>` 36,544; `5-Flood` 29,960
- `obj_desc`: `Estimated Flood Depth` 36,544; `Riverine flood` 29,960
- `notation`: `<null>` 36,544; `Maximum flood extent` 15,535; `Flooded area` 14,425
- `det_method`: `Semi-automatic extraction` 66,504
- `dmg_src_name`: `Not Applicable` 52,079; `Sentinel-1` 8,881; `COSMO-SkyMed` 4,415; `COSMO-SkyMed Second Generation` 1,129
- `value`: `<null>` 29,960; `Below 0.50` 21,615; `0.50 - 1.00` 7,368; `1.00 - 2.00` 5,334; `2.00 - 4.00` 2,064; `4.00 - 6.00` 163

`notation` = `Maximum flood extent` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr774/emsr774-observed-event/emsr774-observed-event.parquet')
WHERE "notation" = 'Maximum flood extent'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR774](../README.md).
- AOI outlines: `aoi_number` joins [emsr774-analysis-extent](../emsr774-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR774' selects these rows.
