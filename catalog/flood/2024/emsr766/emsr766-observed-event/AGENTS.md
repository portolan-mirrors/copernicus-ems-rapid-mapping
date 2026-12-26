# emsr766-observed-event: agent guide

EMSR766, Flood in Croatia (Croatia), activated 2024-09-24. AOIs: 01 Osijek, 02 Vukovar.

Layers `floodDepthA`, `observedEventA`, `maximumFloodExtentA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR766_AOI01_DEL_MONIT01_v1.zip`, `EMSR766_AOI01_DEL_MONIT02_v1.zip`, `EMSR766_AOI01_DEL_PRODUCT_v1.zip`, `EMSR766_AOI02_DEL_MONIT01_v1.zip`, `EMSR766_AOI02_DEL_MONIT02_v1.zip`, `EMSR766_AOI02_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 6,326; `observedEventA` 1,798; `maximumFloodExtentA` 1,757
- `product_type`: `DEL` 9,881
- `event_type`: `<null>` 6,326; `5-Flood` 3,555
- `obj_desc`: `Estimated Flood Depth` 6,326; `Riverine flood` 3,555
- `notation`: `<null>` 6,326; `Flooded area` 1,798; `Maximum flood extent` 1,757
- `det_method`: `Semi-automatic extraction` 9,881
- `dmg_src_name`: `Not Applicable` 8,083; `COSMO-SkyMed` 1,365; `PAZ-1` 433
- `value`: `<null>` 3,555; `Below 0.50` 3,518; `0.50 - 1.00` 1,847; `1.00 - 2.00` 623; `2.00 - 4.00` 225; `4.00 - 6.00` 113

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr766/emsr766-observed-event/emsr766-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR766](../README.md).
- AOI outlines: `aoi_number` joins [emsr766-analysis-extent](../emsr766-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR766' selects these rows.
