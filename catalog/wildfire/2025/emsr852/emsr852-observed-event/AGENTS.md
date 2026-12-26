# emsr852-observed-event: agent guide

EMSR852, Wildfire in New Caledonia (France, New Caledonia), activated 2025-12-07. AOIs: 01 Isle of Pines.

Layers `observedEventA`, `observedEventP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR852_AOI01_DEL_MONIT01_v1.zip`, `EMSR852_AOI01_DEL_PRODUCT_v1.zip`, `EMSR852_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 26; `observedEventP` 17
- `product_type`: `DEL` 37; `GRA` 6
- `event_type`: `8-Wildfire` 43
- `obj_desc`: `Forest Fire` 43
- `notation`: `Burnt area` 26; `Active Flames` 17
- `det_method`: `Semi-automatic extraction` 26; `Photo-interpretation` 17
- `dmg_src_name`: `PlanetScope` 24; `GeoSat-2` 13; `Legion` 6

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr852/emsr852-observed-event/emsr852-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR852](../README.md).
- AOI outlines: `aoi_number` joins [emsr852-analysis-extent](../emsr852-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR852' selects these rows.
