# emsr682-observed-event: agent guide

EMSR682, Wildfire in Portbou, Spain (Spain), activated 2023-08-05. AOIs: 01 Portbou.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR682_AOI01_FEP_PRODUCT_v1.zip`, `EMSR682_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 10
- `product_type`: `GRA` 9; `FEP` 1
- `event_type`: `8-Wildfire` 10
- `obj_desc`: `Forest Fire` 10
- `notation`: `Burnt area` 10
- `det_method`: `Photo-interpretation` 10
- `dmg_src_name`: `Pleiades-1A-1B` 9; `Sentinel-3` 1

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr682/emsr682-observed-event/emsr682-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR682](../README.md).
- AOI outlines: `aoi_number` joins [emsr682-analysis-extent](../emsr682-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR682' selects these rows.
