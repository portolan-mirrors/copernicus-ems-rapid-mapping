# emsr822-observed-event: agent guide

EMSR822, Wildfire in Bulgaria and Republic of Serbia (Bulgaria), activated 2025-07-26. AOIs: 01 Rani lug, 02 Strumiany, 03 Lesovo.

Layers `observedEventA`, `observedEventP`, `observedEventL`, `previousObservedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR822_AOI01_DEL_PRODUCT_v1.zip`, `EMSR822_AOI02_DEL_MONIT01_v1.zip`, `EMSR822_AOI02_DEL_MONIT02_v1.zip`, `EMSR822_AOI02_DEL_MONIT03_v1.zip`, `EMSR822_AOI02_DEL_MONIT04_v1.zip`, `EMSR822_AOI02_DEL_PRODUCT_v1.zip`, `EMSR822_AOI02_FEP_PRODUCT_v1.zip`, `EMSR822_AOI02_GRA_PRODUCT_v1.zip`, `EMSR822_AOI03_DEL_PRODUCT_v1.zip`, `EMSR822_AOI03_FEP_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 2,889; `observedEventP` 91; `observedEventL` 21; `previousObservedEventA` 18
- `product_type`: `DEL` 2,292; `GRA` 634; `FEP` 93
- `event_type`: `8-Wildfire` 3,019
- `obj_desc`: `Forest Fire` 3,019
- `notation`: `Burnt area` 2,889; `Active Flames` 91; `Fire Fronts` 21; `Previous burnt area` 18
- `det_method`: `Semi-automatic extraction` 2,904; `Photo-interpretation` 115
- `dmg_src_name`: `SPOT-6-7` 1,247; `GeoEye-1` 634; `GeoSat-2` 553; `WorldView-2` 474; `Sentinel-2` 111

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr822/emsr822-observed-event/emsr822-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR822](../README.md).
- AOI outlines: `aoi_number` joins [emsr822-analysis-extent](../emsr822-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR822' selects these rows.
