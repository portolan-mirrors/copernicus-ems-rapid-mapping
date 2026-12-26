# emsr737-observed-event: agent guide

EMSR737, Wildfire in Korinthia, Greece (Greece), activated 2024-07-13. AOIs: 01 Stimagka.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR737_AOI01_DEL_MONIT01_v3.zip`, `EMSR737_AOI01_DEL_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `observedEventA` 11
- `product_type`: `DEL` 11
- `event_type`: `8-Wildfire` 11
- `obj_desc`: `Forest Fire` 11
- `notation`: `Burnt area` 11
- `det_method`: `Photo-interpretation` 11
- `dmg_src_name`: `Pleiades-1A-1B` 7; `Sentinel-2` 4

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr737/emsr737-observed-event/emsr737-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR737](../README.md).
- AOI outlines: `aoi_number` joins [emsr737-analysis-extent](../emsr737-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR737' selects these rows.
