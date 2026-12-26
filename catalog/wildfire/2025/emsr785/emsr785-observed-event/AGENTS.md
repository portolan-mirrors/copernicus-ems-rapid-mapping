# emsr785-observed-event: agent guide

EMSR785, Wildfire in Amsterdam Island, France (France), activated 2025-01-16. AOIs: 01 Amsterdam Island.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR785_AOI01_DEL_MONIT01_v1.zip`, `EMSR785_AOI01_DEL_MONIT02_v1.zip`, `EMSR785_AOI01_DEL_MONIT03_v1.zip`, `EMSR785_AOI01_DEL_MONIT04_v1.zip`, `EMSR785_AOI01_DEL_MONIT05_v1.zip`, `EMSR785_AOI01_DEL_MONIT06_v1.zip`, `EMSR785_AOI01_DEL_MONIT07_v1.zip`, `EMSR785_AOI01_DEL_MONIT08_v1.zip`, `EMSR785_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 765; `observedEventP` 139; `observedEventL` 12
- `product_type`: `DEL` 916
- `event_type`: `8-Wildfire` 916
- `obj_desc`: `Forest Fire` 791; `Land fire: Brush, bush, Pasture` 125
- `notation`: `Burnt area` 765; `Active Flames` 139; `Fire Fronts` 12
- `det_method`: `Semi-automatic extraction` 765; `Photo-interpretation` 151
- `dmg_src_name`: `Pleiades-1A-1B` 693; `GeoEye-1` 165; `WorldView-2` 58

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr785/emsr785-observed-event/emsr785-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR785](../README.md).
- AOI outlines: `aoi_number` joins [emsr785-analysis-extent](../emsr785-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR785' selects these rows.
