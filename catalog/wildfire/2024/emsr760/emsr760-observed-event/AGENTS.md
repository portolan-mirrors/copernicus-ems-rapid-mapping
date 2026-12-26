# emsr760-observed-event: agent guide

EMSR760, Wildfire in Portugal (Portugal), activated 2024-09-16. AOIs: 01 Sever do Vouga, 02 Regiao Norte e Centro, 03 Regiao Centro, 04 Regiao Norte.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR760_AOI01_DEL_MONIT01_v1.zip`, `EMSR760_AOI01_DEL_MONIT02_v1.zip`, `EMSR760_AOI01_DEL_MONIT03_v1.zip`, `EMSR760_AOI01_DEL_PRODUCT_v1.zip`, `EMSR760_AOI02_DEL_MONIT01_v1.zip`, `EMSR760_AOI02_DEL_MONIT02_v1.zip`, `EMSR760_AOI02_DEL_PRODUCT_v1.zip`, `EMSR760_AOI03_DEL_MONIT01_v1.zip`, `EMSR760_AOI03_DEL_PRODUCT_v1.zip`, `EMSR760_AOI04_DEL_MONIT01_v1.zip`, `EMSR760_AOI04_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 2,852; `observedEventP` 205; `observedEventL` 117
- `product_type`: `DEL` 3,174
- `event_type`: `8-Wildfire` 3,174
- `obj_desc`: `Forest Fire` 3,174
- `notation`: `Burnt area` 2,852; `Active Flames` 205; `Fire Fronts` 117
- `det_method`: `Semi-automatic extraction` 1,817; `Photo-interpretation` 1,357
- `dmg_src_name`: `WorldView-2` 2,336; `WorldView-3` 462; `GeoEye-1` 228; `SPOT-6-7` 148

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr760/emsr760-observed-event/emsr760-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR760](../README.md).
- AOI outlines: `aoi_number` joins [emsr760-analysis-extent](../emsr760-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR760' selects these rows.
