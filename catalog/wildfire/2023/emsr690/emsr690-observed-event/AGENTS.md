# emsr690-observed-event: agent guide

EMSR690, Wildfire in North Attica, Greece (Greece), activated 2023-08-23. AOIs: 01 Parnitha Mountain.

Layers `observedEventP`, `observedEventL`, `observedEventA`, `previousObservedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR690_AOI01_DEL_MONIT01_v2.zip`, `EMSR690_AOI01_DEL_MONIT02_v1.zip`, `EMSR690_AOI01_DEL_MONIT03_v1.zip`, `EMSR690_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventP` 89; `observedEventL` 32; `observedEventA` 27; `previousObservedEventA` 6
- `product_type`: `DEL` 154
- `event_type`: `8-Wildfire` 154
- `obj_desc`: `Forest Fire` 154
- `notation`: `Active Flames` 89; `Fire Fronts` 32; `Burnt area` 27; `Previous burnt area` 6
- `det_method`: `Photo-interpretation` 154
- `dmg_src_name`: `GeoEye-1` 101; `Sentinel-2` 47; `WorldView-2` 6

`notation` = `Active Flames` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr690/emsr690-observed-event/emsr690-observed-event.parquet')
WHERE "notation" = 'Active Flames'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR690](../README.md).
- AOI outlines: `aoi_number` joins [emsr690-analysis-extent](../emsr690-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR690' selects these rows.
