# emsr859-observed-event: agent guide

EMSR859, Wildfires in the Biobio and Nuble Regions, Chile (Chile), activated 2026-01-21. AOIs: 01 San Rosendo, 02 Chiguaihue, 03 Santa Barbara, 04 Conception.

Layers `observedEventA`, `previousObservedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR859_AOI01_GRA_PRODUCT_v3.zip`, `EMSR859_AOI02_DEL_MONIT01_v1.zip`, `EMSR859_AOI02_DEL_MONIT02_v2.zip`, `EMSR859_AOI02_DEL_MONIT03_v2.zip`, `EMSR859_AOI02_DEL_PRODUCT_v1.zip`, `EMSR859_AOI02_GRA_PRODUCT_v3.zip`, `EMSR859_AOI03_DEL_MONIT01_v2.zip`, `EMSR859_AOI03_DEL_PRODUCT_v2.zip`, `EMSR859_AOI03_GRA_PRODUCT_v1.zip`, `EMSR859_AOI04_DEL_MONIT01_v1.zip`, `EMSR859_AOI04_DEL_MONIT02_v1.zip`, `EMSR859_AOI04_DEL_MONIT03_v1.zip`, `EMSR859_AOI04_DEL_PRODUCT_v2.zip`, `EMSR859_AOI04_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 103,171; `previousObservedEventA` 78; `observedEventP` 65; `observedEventL` 6
- `product_type`: `GRA` 74,910; `DEL` 28,410
- `event_type`: `8-Wildfire` 103,320
- `obj_desc`: `Forest Fire` 103,132; `Land fire: Brush, bush, Pasture` 188
- `notation`: `Burnt area` 103,171; `Previous burnt area` 78; `Active Flames` 65; `Fire Fronts` 6
- `det_method`: `Semi-automatic extraction` 102,193; `Photo-interpretation` 1,127
- `dmg_src_name`: `SPOT-6-7` 73,923; `Legion` 25,078; `Pleiades-1A-1B` 1,701; `PlanetScope` 1,290; `Sentinel-2` 1,283; `ESRI World Imagery` 45

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr859/emsr859-observed-event/emsr859-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR859](../README.md).
- AOI outlines: `aoi_number` joins [emsr859-analysis-extent](../emsr859-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR859' selects these rows.
