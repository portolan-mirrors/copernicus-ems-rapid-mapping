# emsr735-observed-event: agent guide

EMSR735, Wildfire in Kos, Greece (Greece), activated 2024-07-02. AOIs: 01 Kos.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR735_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 26
- `product_type`: `GRA` 26
- `event_type`: `8-Wildfire` 26
- `obj_desc`: `Forest Fire` 26
- `notation`: `Burnt area` 26
- `det_method`: `Semi-automatic extraction` 26
- `dmg_src_name`: `GeoEye-1` 26

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr735/emsr735-observed-event/emsr735-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR735](../README.md).
- AOI outlines: `aoi_number` joins [emsr735-analysis-extent](../emsr735-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR735' selects these rows.
