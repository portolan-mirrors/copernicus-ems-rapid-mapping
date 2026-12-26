# emsr913-observed-event: agent guide

EMSR913, Wildfire in Huelva, Spain (Spain), activated 2026-08-07. AOIs: 01 Niebla.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR913_AOI01_DEL_MONIT01_v2.zip`, `EMSR913_AOI01_DEL_MONIT02_v1.zip`, `EMSR913_AOI01_DEL_MONIT03_v1.zip`, `EMSR913_AOI01_DEL_MONIT04_v2.zip`, `EMSR913_AOI01_DEL_MONIT05_v1.zip`, `EMSR913_AOI01_DEL_MONIT06_v1.zip`, `EMSR913_AOI01_DEL_PRODUCT_v1.zip`, `EMSR913_AOI01_FEP_PRODUCT_v1.zip`, `EMSR913_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 10,530; `observedEventP` 682; `observedEventL` 307
- `product_type`: `DEL` 9,502; `GRA` 1,992; `FEP` 25
- `event_type`: `8-Wildfire` 11,519
- `obj_desc`: `Forest Fire` 11,519
- `notation`: `Burnt area` 10,530; `Active Flames` 682; `Fire Fronts` 307
- `det_method`: `Semi-automatic extraction` 10,530; `Photo-interpretation` 989
- `dmg_src_name`: `Legion` 7,623; `WorldView-3` 1,992; `SPOT-6-7` 1,879; `PlanetScope` 25

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr913/emsr913-observed-event/emsr913-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR913](../README.md).
- AOI outlines: `aoi_number` joins [emsr913-analysis-extent](../emsr913-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR913' selects these rows.
