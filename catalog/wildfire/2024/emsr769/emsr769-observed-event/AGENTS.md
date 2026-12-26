# emsr769-observed-event: agent guide

EMSR769, Wildfire in Geraki, Greece (Greece), activated 2024-10-04. AOIs: 01 Geraki.

Layers `observedEventA`, `previousObservedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR769_AOI01_GRA_MONIT01_v1.zip`, `EMSR769_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 40; `previousObservedEventA` 2
- `product_type`: `GRA` 42
- `event_type`: `8-Wildfire` 42
- `obj_desc`: `Forest Fire` 42
- `notation`: `Burnt area` 40; `Previous burnt area` 2
- `det_method`: `Semi-automatic extraction` 29; `Photo-interpretation` 13
- `dmg_src_name`: `Pleiades-1A-1B` 40; `Sentinel-2` 2

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr769/emsr769-observed-event/emsr769-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR769](../README.md).
- AOI outlines: `aoi_number` joins [emsr769-analysis-extent](../emsr769-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR769' selects these rows.
