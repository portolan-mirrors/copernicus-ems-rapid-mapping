# emsr875-observed-event: agent guide

EMSR875, Wildfire in Bavaria, Germany (Germany), activated 2026-05-05. AOIs: 01 Sauruesselkopf.

Layers `observedEventA`, `observedEventP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR875_AOI01_DEL_PRODUCT_v1.zip`, `EMSR875_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 52; `observedEventP` 2
- `product_type`: `DEL` 33; `GRA` 21
- `event_type`: `8-Wildfire` 54
- `obj_desc`: `Forest Fire` 54
- `notation`: `Burnt area` 52; `Active Flames` 2
- `det_method`: `Photo-interpretation` 54
- `dmg_src_name`: `PlanetScope` 33; `Legion` 21

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr875/emsr875-observed-event/emsr875-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR875](../README.md).
- AOI outlines: `aoi_number` joins [emsr875-analysis-extent](../emsr875-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR875' selects these rows.
