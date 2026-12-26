# emsr884-observed-event: agent guide

EMSR884, Earthquake in Venezuela (Venezuela), activated 2026-06-25. AOIs: 00 Central Coastal Venezuela.

Layers `groundMovementA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR884_AOI00_GRM_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `groundMovementA` 615
- `product_type`: `GRM` 615
- `obj_desc`: `LOS Displacement` 615
- `det_method`: `Automatic extraction` 615
- `dmg_src_name`: `Not Applicable` 615
- `value`: `0.05 to 0.1` 189; `0.1 to 0.2` 131; `0 to 0.05` 105; `-0.05 to 0` 86; `0.2 to 0.5` 64; `-0.1 to -0.05` 28; `-0.2 to -0.1` 9; `-0.5 to -0.2` 2; `Above 0.5` 1

Rows by layer and product:

```sql
SELECT source_layer, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr884/emsr884-observed-event/emsr884-observed-event.parquet')
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR884](../README.md).
- AOI outlines: `aoi_number` joins [emsr884-analysis-extent](../emsr884-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../combined/observed-events/README.md); `activation` = 'EMSR884' selects these rows.
