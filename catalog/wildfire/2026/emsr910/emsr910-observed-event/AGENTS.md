# emsr910-observed-event: agent guide

EMSR910, Wildfire in Achaia, Greece (Greece), activated 2026-08-01. AOIs: 01 Kamares.

Layers `observedEventA`, `observedEventP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR910_AOI01_DEL_PRODUCT_v1.zip`, `EMSR910_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 52; `observedEventP` 1
- `product_type`: `DEL` 29; `GRA` 24
- `event_type`: `8-Wildfire` 53
- `obj_desc`: `Forest Fire` 53
- `notation`: `Burnt area` 52; `Active Flames` 1
- `det_method`: `Semi-automatic extraction` 52; `Photo-interpretation` 1
- `dmg_src_name`: `Sentinel-2` 29; `Legion` 24

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr910/emsr910-observed-event/emsr910-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR910](../README.md).
- AOI outlines: `aoi_number` joins [emsr910-analysis-extent](../emsr910-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR910' selects these rows.
