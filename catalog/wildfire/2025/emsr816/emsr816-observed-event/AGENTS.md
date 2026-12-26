# emsr816-observed-event: agent guide

EMSR816, Wildfire in Albania (Albania), activated 2025-07-23. AOIs: 01 Gure Lure, 02 Dukat.

Layers `observedEventA`, `observedEventP`, `previousObservedEventA`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR816_AOI01_DEL_MONIT01_v1.zip`, `EMSR816_AOI01_DEL_MONIT02_v1.zip`, `EMSR816_AOI01_DEL_MONIT03_v1.zip`, `EMSR816_AOI01_DEL_MONIT04_v2.zip`, `EMSR816_AOI01_DEL_PRODUCT_v1.zip`, `EMSR816_AOI01_FEP_PRODUCT_v1.zip`, `EMSR816_AOI01_GRA_PRODUCT_v1.zip`, `EMSR816_AOI02_DEL_MONIT01_v1.zip`, `EMSR816_AOI02_DEL_PRODUCT_v1.zip`, `EMSR816_AOI02_FEP_PRODUCT_v1.zip`, `EMSR816_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 2,089; `observedEventP` 80; `previousObservedEventA` 12; `observedEventL` 9
- `product_type`: `DEL` 1,411; `GRA` 683; `FEP` 96
- `event_type`: `8-Wildfire` 2,190
- `obj_desc`: `Forest Fire` 2,190
- `notation`: `Burnt area` 2,089; `Active Flames` 80; `Previous burnt area` 12; `Fire Fronts` 9
- `det_method`: `Semi-automatic extraction` 2,084; `Photo-interpretation` 106
- `dmg_src_name`: `SPOT-6-7` 937; `WorldView-3` 632; `Pleiades-1A-1B` 338; `Sentinel-2` 204; `GeoSat-2` 79

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr816/emsr816-observed-event/emsr816-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR816](../README.md).
- AOI outlines: `aoi_number` joins [emsr816-analysis-extent](../emsr816-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR816' selects these rows.
