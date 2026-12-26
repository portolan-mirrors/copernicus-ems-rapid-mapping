# emsr733-observed-event: agent guide

EMSR733, Wildfire in Attica, Greece (Greece), activated 2024-07-01. AOIs: 01 Katsimidhi, 02 Stamata, 03 Keratea.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR733_AOI01_GRA_PRODUCT_v1.zip`, `EMSR733_AOI02_GRA_PRODUCT_v1.zip`, `EMSR733_AOI03_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 15
- `product_type`: `GRA` 15
- `event_type`: `8-Wildfire` 15
- `obj_desc`: `Forest Fire` 15
- `notation`: `Burnt area` 15
- `det_method`: `Photo-interpretation` 15
- `dmg_src_name`: `WorldView-3` 15

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr733/emsr733-observed-event/emsr733-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR733](../README.md).
- AOI outlines: `aoi_number` joins [emsr733-analysis-extent](../emsr733-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR733' selects these rows.
