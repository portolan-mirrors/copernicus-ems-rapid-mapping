# emsr824-observed-event: agent guide

EMSR824, Wildfire in Portugal (Portugal), activated 2025-07-29. AOIs: 01 Arouca, 02 Ponte da Barca, 03 Vila Real.

Layers `observedEventA`, `observedEventP`, `observedEventL`, `previousObservedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR824_AOI01_DEL_MONIT01_v1.zip`, `EMSR824_AOI01_DEL_MONIT02_v1.zip`, `EMSR824_AOI01_DEL_PRODUCT_v1.zip`, `EMSR824_AOI02_DEL_MONIT01_v1.zip`, `EMSR824_AOI02_DEL_MONIT02_v1.zip`, `EMSR824_AOI02_DEL_MONIT03_v1.zip`, `EMSR824_AOI02_DEL_MONIT04_v1.zip`, `EMSR824_AOI02_DEL_MONIT05_v1.zip`, `EMSR824_AOI02_DEL_MONIT06_v1.zip`, `EMSR824_AOI02_DEL_PRODUCT_v1.zip`, `EMSR824_AOI02_FEP_PRODUCT_v1.zip`, `EMSR824_AOI03_DEL_MONIT01_v1.zip`, `EMSR824_AOI03_DEL_MONIT02_v1.zip`, `EMSR824_AOI03_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 3,329; `observedEventP` 82; `observedEventL` 68; `previousObservedEventA` 52
- `product_type`: `DEL` 3,516; `FEP` 15
- `event_type`: `8-Wildfire` 3,531
- `obj_desc`: `Forest Fire` 3,531
- `notation`: `Burnt area` 3,329; `Active Flames` 82; `Fire Fronts` 68; `Previous burnt area` 52
- `det_method`: `Semi-automatic extraction` 2,667; `Photo-interpretation` 864
- `dmg_src_name`: `SPOT-6-7` 1,674; `Pleiades-1A-1B` 733; `WorldView-2` 705; `Legion` 222; `WorldView-3` 83; `Sentinel-2` 67; `GeoSat-2` 47

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr824/emsr824-observed-event/emsr824-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR824](../README.md).
- AOI outlines: `aoi_number` joins [emsr824-analysis-extent](../emsr824-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR824' selects these rows.
