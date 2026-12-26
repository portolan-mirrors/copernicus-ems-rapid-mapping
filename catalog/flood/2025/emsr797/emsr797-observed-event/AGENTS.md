# emsr797-observed-event: agent guide

EMSR797, Flood in northern Bosnia-Herzegovina (Bosnia and Herzegovina), activated 2025-03-27. AOIs: 01 Kotor Varos, 02 Stanari, 03 Teslic.

Layers `floodDepthA`, `observedEventA`, `maximumFloodExtentA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR797_AOI01_DEL_MONIT01_v2.zip`, `EMSR797_AOI01_DEL_PRODUCT_v2.zip`, `EMSR797_AOI02_DEL_MONIT01_v1.zip`, `EMSR797_AOI02_DEL_PRODUCT_v1.zip`, `EMSR797_AOI03_DEL_MONIT01_v1.zip`, `EMSR797_AOI03_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 599; `observedEventA` 278; `maximumFloodExtentA` 209
- `product_type`: `DEL` 1,086
- `event_type`: `<null>` 599; `5-Flood` 487
- `obj_desc`: `Estimated Flood Depth` 599; `Riverine flood` 487
- `notation`: `<null>` 599; `Flooded area` 278; `Maximum flood extent` 209
- `det_method`: `Semi-automatic extraction` 1,086
- `dmg_src_name`: `Not Applicable` 808; `PAZ-1` 200; `COSMO-SkyMed` 78
- `value`: `<null>` 487; `Below 0.50` 320; `2.00 - 4.00` 126; `0.50 - 1.00` 76; `4.00 - 6.00` 41; `1.00 - 2.00` 36

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr797/emsr797-observed-event/emsr797-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR797](../README.md).
- AOI outlines: `aoi_number` joins [emsr797-analysis-extent](../emsr797-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR797' selects these rows.
