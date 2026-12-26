# emsr685-observed-event: agent guide

EMSR685, Fire in Tenerife, Spain (Spain), activated 2023-08-16. AOIs: 01 Candelaria.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR685_AOI01_DEL_MONIT01_v2.zip`, `EMSR685_AOI01_DEL_MONIT02_v1.zip`, `EMSR685_AOI01_DEL_PRODUCT_v1.zip`, `EMSR685_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 142; `observedEventP` 140; `observedEventL` 14
- `product_type`: `DEL` 243; `GRA` 53
- `event_type`: `8-Wildfire` 296
- `obj_desc`: `Forest Fire` 296
- `notation`: `Burnt area` 142; `Active Flames` 140; `Fire Fronts` 14
- `det_method`: `Photo-interpretation` 296
- `dmg_src_name`: `GeoEye-1` 111; `WorldView-3` 100; `Sentinel-2` 85

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr685/emsr685-observed-event/emsr685-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR685](../README.md).
- AOI outlines: `aoi_number` joins [emsr685-analysis-extent](../emsr685-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR685' selects these rows.
