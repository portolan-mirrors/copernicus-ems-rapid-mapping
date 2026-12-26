# emsr902-observed-event: agent guide

EMSR902, Wildfire in Biscarrosse, France (France), activated 2026-07-24. AOIs: 01 Biscarrosse.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR902_AOI01_DEL_MONIT01_v2.zip`, `EMSR902_AOI01_DEL_PRODUCT_v1.zip`, `EMSR902_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 2,410; `observedEventP` 51; `observedEventL` 10
- `product_type`: `GRA` 1,607; `DEL` 864
- `event_type`: `8-Wildfire` 2,471
- `obj_desc`: `Forest Fire` 2,471
- `notation`: `Burnt area` 2,410; `Active Flames` 51; `Fire Fronts` 10
- `det_method`: `Semi-automatic extraction` 2,404; `Photo-interpretation` 67
- `dmg_src_name`: `Legion` 2,442; `Sentinel-2` 29

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr902/emsr902-observed-event/emsr902-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR902](../README.md).
- AOI outlines: `aoi_number` joins [emsr902-analysis-extent](../emsr902-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR902' selects these rows.
