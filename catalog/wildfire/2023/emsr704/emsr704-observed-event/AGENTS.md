# emsr704-observed-event: agent guide

EMSR704, Wildfire in Valencia region, Spain (Spain), activated 2023-11-02. AOIs: 01 Villalonga.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR704_AOI01_DEL_PRODUCT_v2.zip`, `EMSR704_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 41; `observedEventP` 13; `observedEventL` 4
- `product_type`: `DEL` 37; `GRA` 21
- `event_type`: `8-Wildfire` 58
- `obj_desc`: `Forest Fire` 58
- `notation`: `Burnt area` 41; `Active Flames` 13; `Fire Fronts` 4
- `det_method`: `Photo-interpretation` 58
- `dmg_src_name`: `SPOT-6-7` 37; `SkySat` 11; `PlanetScope` 10

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr704/emsr704-observed-event/emsr704-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR704](../README.md).
- AOI outlines: `aoi_number` joins [emsr704-analysis-extent](../emsr704-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR704' selects these rows.
