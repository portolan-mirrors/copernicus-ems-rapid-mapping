# emsr752-observed-event: agent guide

EMSR752, Wildfires in Saxony-Anhalt, Germany (Germany), activated 2024-09-07. AOIs: 01 Wernigerode, 02 Oranienbaum.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR752_AOI01_FEP_PRODUCT_v2.zip`, `EMSR752_AOI01_GRA_PRODUCT_v1.zip`, `EMSR752_AOI02_FEP_PRODUCT_v1.zip`, `EMSR752_AOI02_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 10; `observedEventP` 6; `observedEventL` 1
- `product_type`: `FEP` 11; `GRA` 6
- `event_type`: `8-Wildfire` 17
- `obj_desc`: `Forest Fire` 17
- `notation`: `Burnt area` 10; `Active Flames` 6; `Fire Fronts` 1
- `det_method`: `Photo-interpretation` 15; `Semi-automatic extraction` 2
- `dmg_src_name`: `Sentinel-2` 11; `WorldView-2` 5; `GeoEye-1` 1

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr752/emsr752-observed-event/emsr752-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR752](../README.md).
- AOI outlines: `aoi_number` joins [emsr752-analysis-extent](../emsr752-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR752' selects these rows.
