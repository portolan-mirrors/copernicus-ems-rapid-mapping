# emsr858-observed-event: agent guide

EMSR858, Flood in  Southern Italy (Italy), activated 2026-01-19. AOIs: 08 Muravera, 10 Orosei, 12 Capo Comino, 13 Quirra, 14 Capoterra.

Layers `floodDepthA`, `observedEventA`, `modelledEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR858_AOI08_DEL_PRODUCT_v1.zip`, `EMSR858_AOI08_GRA_PRODUCT_v1.zip`, `EMSR858_AOI10_DEL_PRODUCT_v1.zip`, `EMSR858_AOI10_GRA_PRODUCT_v1.zip`, `EMSR858_AOI12_GRA_PRODUCT_v1.zip`, `EMSR858_AOI13_DEL_PRODUCT_v1.zip`, `EMSR858_AOI14_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 618; `observedEventA` 372; `modelledEventA` 236
- `product_type`: `DEL` 1,045; `GRA` 181
- `event_type`: `<null>` 618; `5-Flood` 608
- `obj_desc`: `Estimated Flood Depth` 618; `Riverine flood` 534; `Flash flood` 74
- `notation`: `<null>` 618; `Flooded area` 525; `Flood trace` 83
- `det_method`: `Modelling` 854; `Semi-automatic extraction` 272; `Photo-interpretation` 100
- `dmg_src_name`: `Not Applicable` 854; `ICEYE` 191; `WorldView-2` 74; `Pleiades-1A-1B` 56; `Pleiades Neo` 51
- `value`: `<null>` 608; `Below 0.50` 311; `0.50 to 1.00` 175; `1.00 to 2.00` 102; `2.00 to 4.00` 28; `Above 4.00` 2

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr858/emsr858-observed-event/emsr858-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR858](../README.md).
- AOI outlines: `aoi_number` joins [emsr858-analysis-extent](../emsr858-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR858' selects these rows.
