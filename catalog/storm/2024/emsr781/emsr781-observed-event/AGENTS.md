# emsr781-observed-event: agent guide

EMSR781, Tropical Cyclone CHIDO in Mozambique (Mozambique), activated 2024-12-15. AOIs: 01 Pemba, 05 Mecufi, 08 Lurio.

Layers `floodDepthA`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR781_AOI01_DEL_PRODUCT_v1.zip`, `EMSR781_AOI05_GRA_PRODUCT_v2.zip`, `EMSR781_AOI08_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 3,463; `observedEventA` 2,052
- `product_type`: `DEL` 5,440; `GRA` 75
- `event_type`: `<null>` 3,463; `5-Flood` 2,052
- `obj_desc`: `Estimated Flood Depth` 3,463; `Coastal flood` 1,977; `Flash flood` 75
- `notation`: `<null>` 3,463; `Flooded area` 2,000; `Flood trace` 52
- `det_method`: `Semi-automatic extraction` 5,440; `Photo-interpretation` 75
- `dmg_src_name`: `Not Applicable` 3,463; `RADARSAT-2` 1,977; `Pleiades Neo` 57; `Pleiades-1A-1B` 17; `ESRI World Imagery` 1
- `value`: `<null>` 2,052; `Below 0.50` 1,679; `0.50 - 1.00` 547; `2.00 - 4.00` 470; `1.00 - 2.00` 463; `4.00 - 6.00` 304

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr781/emsr781-observed-event/emsr781-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR781](../README.md).
- AOI outlines: `aoi_number` joins [emsr781-analysis-extent](../emsr781-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR781' selects these rows.
