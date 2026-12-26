# emsr731-observed-event: agent guide

EMSR731, Wildfire in Alpochori, Greece (Greece), activated 2024-06-23. AOIs: 01 Alpochori.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR731_AOI01_DEL_PRODUCT_v1.zip`, `EMSR731_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 73
- `product_type`: `DEL` 41; `GRA` 32
- `event_type`: `8-Wildfire` 73
- `obj_desc`: `Forest Fire` 73
- `notation`: `Burnt area` 73
- `det_method`: `Photo-interpretation` 73
- `dmg_src_name`: `PlanetScope` 41; `WorldView-2` 32

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr731/emsr731-observed-event/emsr731-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR731](../README.md).
- AOI outlines: `aoi_number` joins [emsr731-analysis-extent](../emsr731-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR731' selects these rows.
