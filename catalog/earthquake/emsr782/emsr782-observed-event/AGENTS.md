# emsr782-observed-event: agent guide

EMSR782, Earthquake in Vanuatu (Vanuatu), activated 2024-12-17. AOIs: 01 Port Vila, 03 Rentapao.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR782_AOI01_GRA_PRODUCT_v2.zip`, `EMSR782_AOI03_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 26
- `product_type`: `GRA` 26
- `event_type`: `6-Mass Movement` 26
- `obj_desc`: `Landslide` 26
- `notation`: `Not Applicable` 26
- `det_method`: `Photo-interpretation` 26
- `dmg_src_name`: `Pleiades Neo` 26

`notation` = `Not Applicable` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr782/emsr782-observed-event/emsr782-observed-event.parquet')
WHERE "notation" = 'Not Applicable'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR782](../README.md).
- AOI outlines: `aoi_number` joins [emsr782-analysis-extent](../emsr782-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../combined/observed-events/README.md); `activation` = 'EMSR782' selects these rows.
