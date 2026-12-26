# emsr674-observed-event: agent guide

EMSR674, Wildfire in Eastern Peloponnese Region, Greece (Greece), activated 2023-07-18. AOIs: 01 Isthmia.

Layers `observedEventA`, `observedEventP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR674_AOI01_DEL_PRODUCT_v1.zip`, `EMSR674_AOI01_FEP_PRODUCT_v2.zip`, `EMSR674_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 17; `observedEventP` 3
- `product_type`: `GRA` 15; `DEL` 4; `FEP` 1
- `event_type`: `8-Wildfire` 20
- `obj_desc`: `Forest Fire` 19; `Urban fires` 1
- `notation`: `Burnt area` 17; `Active Flames` 3
- `det_method`: `Photo-interpretation` 19; `Semi-automatic extraction` 1
- `dmg_src_name`: `Pleiades-1A-1B` 15; `Sentinel-2` 4; `Sentinel-3` 1

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr674/emsr674-observed-event/emsr674-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR674](../README.md).
- AOI outlines: `aoi_number` joins [emsr674-analysis-extent](../emsr674-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR674' selects these rows.
