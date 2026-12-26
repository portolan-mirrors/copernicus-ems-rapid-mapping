# emsr811-observed-event: agent guide

EMSR811, Wildfire in Latakia, Syria (Syria), activated 2025-07-07. AOIs: 01 Turkmen Mountain.

Layers `observedEventA`, `previousObservedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR811_AOI01_DEL_MONIT01_v2.zip`, `EMSR811_AOI01_DEL_MONIT02_v2.zip`, `EMSR811_AOI01_DEL_MONIT03_v2.zip`, `EMSR811_AOI01_DEL_MONIT04_v2.zip`, `EMSR811_AOI01_DEL_MONIT05_v2.zip`, `EMSR811_AOI01_DEL_MONIT06_v1.zip`, `EMSR811_AOI01_DEL_MONIT07_v1.zip`, `EMSR811_AOI01_DEL_PRODUCT_v2.zip`, `EMSR811_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 11,839; `previousObservedEventA` 76; `observedEventP` 51; `observedEventL` 1
- `product_type`: `DEL` 10,076; `GRA` 1,891
- `event_type`: `8-Wildfire` 11,967
- `obj_desc`: `Forest Fire` 11,967
- `notation`: `Burnt area` 11,839; `Previous burnt area` 76; `Active Flames` 51; `Fire Fronts` 1
- `det_method`: `Semi-automatic extraction` 11,915; `Photo-interpretation` 52
- `dmg_src_name`: `GeoEye-1` 5,130; `Pleiades-1A-1B` 3,133; `SPOT-6-7` 2,590; `WorldView-3` 1,038; `Sentinel-2` 76

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr811/emsr811-observed-event/emsr811-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR811](../README.md).
- AOI outlines: `aoi_number` joins [emsr811-analysis-extent](../emsr811-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR811' selects these rows.
