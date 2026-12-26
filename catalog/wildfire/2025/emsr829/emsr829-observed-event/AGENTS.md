# emsr829-observed-event: agent guide

EMSR829, Wildfire in Western Greece, Greece (Greece), activated 2025-08-09. AOIs: 01 Hrakleia.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR829_AOI01_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 48
- `product_type`: `DEL` 48
- `event_type`: `8-Wildfire` 48
- `obj_desc`: `Forest Fire` 48
- `notation`: `Burnt area` 48
- `det_method`: `Semi-automatic extraction` 48
- `dmg_src_name`: `PlanetScope` 48

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr829/emsr829-observed-event/emsr829-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR829](../README.md).
- AOI outlines: `aoi_number` joins [emsr829-analysis-extent](../emsr829-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR829' selects these rows.
