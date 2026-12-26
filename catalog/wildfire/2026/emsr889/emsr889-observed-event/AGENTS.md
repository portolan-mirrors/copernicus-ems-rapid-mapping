# emsr889-observed-event: agent guide

EMSR889, Wildfire in Pyrenees Regional Park, France (France), activated 2026-07-07. AOIs: 01 Trevillach.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR889_AOI01_FEP_PRODUCT_v1.zip`, `EMSR889_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 791; `observedEventP` 31; `observedEventL` 6
- `product_type`: `GRA` 760; `FEP` 68
- `event_type`: `8-Wildfire` 828
- `obj_desc`: `Forest Fire` 828
- `notation`: `Burnt area` 791; `Active Flames` 31; `Fire Fronts` 6
- `det_method`: `Semi-automatic extraction` 791; `Photo-interpretation` 37
- `dmg_src_name`: `Legion` 760; `Sentinel-2` 68

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr889/emsr889-observed-event/emsr889-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR889](../README.md).
- AOI outlines: `aoi_number` joins [emsr889-analysis-extent](../emsr889-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR889' selects these rows.
