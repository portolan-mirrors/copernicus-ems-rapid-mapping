# emsr667-observed-event: agent guide

EMSR667, Wildfire in Caceres, Spain (Spain), activated 2023-05-19. AOIs: 01 Pinofranqueado.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR667_AOI01_DEL_PRODUCT_v2.zip`, `EMSR667_AOI01_GRA_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `observedEventA` 45; `observedEventP` 33; `observedEventL` 18
- `product_type`: `DEL` 52; `GRA` 44
- `event_type`: `8-Wildfire` 96
- `obj_desc`: `Forest Fire` 96
- `notation`: `Burnt area` 45; `Active Flames` 33; `Fire Fronts` 18
- `det_method`: `Photo-interpretation` 96
- `dmg_src_name`: `Sentinel-2` 92; `SPOT-6-7` 4

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr667/emsr667-observed-event/emsr667-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR667](../README.md).
- AOI outlines: `aoi_number` joins [emsr667-analysis-extent](../emsr667-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR667' selects these rows.
