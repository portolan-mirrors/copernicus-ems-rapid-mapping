# emsr915-observed-event: agent guide

EMSR915, Wildfire in Mallakaster municipality, Albania (Albania), activated 2026-08-10. AOIs: 01 Riban.

Layers `observedEventA`, `previousObservedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR915_AOI01_DEL_MONIT01_v1.zip`, `EMSR915_AOI01_DEL_MONIT02_v1.zip`, `EMSR915_AOI01_DEL_MONIT03_v1.zip`, `EMSR915_AOI01_DEL_MONIT04_v1.zip`, `EMSR915_AOI01_DEL_PRODUCT_v1.zip`, `EMSR915_AOI01_FEP_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 898; `previousObservedEventA` 25; `observedEventP` 18; `observedEventL` 2
- `product_type`: `DEL` 925; `FEP` 18
- `event_type`: `8-Wildfire` 943
- `obj_desc`: `Forest Fire` 943
- `notation`: `Burnt area` 898; `Previous burnt area` 25; `Active Flames` 18; `Fire Fronts` 2
- `det_method`: `Semi-automatic extraction` 931; `Photo-interpretation` 12
- `dmg_src_name`: `Legion` 520; `SPOT-6-7` 305; `Sentinel-2` 62; `GeoSat-2` 38; `<null>` 18

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr915/emsr915-observed-event/emsr915-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR915](../README.md).
- AOI outlines: `aoi_number` joins [emsr915-analysis-extent](../emsr915-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR915' selects these rows.
