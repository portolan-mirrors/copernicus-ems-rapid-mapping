# emsr677-observed-event: agent guide

EMSR677, Wildfire in Corfu, Greece (Greece), activated 2023-07-24. AOIs: 01 Kerkira.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR677_AOI01_DEL_MONIT01_v1.zip`, `EMSR677_AOI01_DEL_MONIT02_v1.zip`, `EMSR677_AOI01_DEL_MONIT03_v1.zip`, `EMSR677_AOI01_DEL_PRODUCT_v1.zip`, `EMSR677_AOI01_FEP_PRODUCT_v1.zip`, `EMSR677_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 69; `observedEventP` 24; `observedEventL` 8
- `product_type`: `DEL` 84; `GRA` 16; `FEP` 1
- `event_type`: `8-Wildfire` 101
- `obj_desc`: `Forest Fire` 101
- `notation`: `Burnt area` 69; `Active Flames` 24; `Fire Fronts` 8
- `det_method`: `Photo-interpretation` 101
- `dmg_src_name`: `Pleiades-1A-1B` 49; `Sentinel-2` 30; `GeoEye-1` 21; `Sentinel-3` 1

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr677/emsr677-observed-event/emsr677-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR677](../README.md).
- AOI outlines: `aoi_number` joins [emsr677-analysis-extent](../emsr677-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR677' selects these rows.
