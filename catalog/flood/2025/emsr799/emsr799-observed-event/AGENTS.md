# emsr799-observed-event: agent guide

EMSR799, Flood in Bolivia (Bolivia), activated 2025-04-11. AOIs: 02 Rio Desaguadero, 03 Rio Mamore, 04 Toledo.

Layers `floodDepthA`, `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR799_AOI02_DEL_PRODUCT_v1.zip`, `EMSR799_AOI02_FEP_PRODUCT_v1.zip`, `EMSR799_AOI03_DEL_PRODUCT_v1.zip`, `EMSR799_AOI03_FEP_PRODUCT_v1.zip`, `EMSR799_AOI03_GRA_PRODUCT_v1.zip`, `EMSR799_AOI04_DEL_PRODUCT_v1.zip`, `EMSR799_AOI04_FEP_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `floodDepthA` 4,959; `observedEventA` 3,666
- `product_type`: `DEL` 7,110; `FEP` 766; `GRA` 749
- `event_type`: `<null>` 4,959; `5-Flood` 3,666
- `obj_desc`: `Estimated Flood Depth` 4,959; `Riverine flood` 3,666
- `notation`: `<null>` 4,959; `Flooded area` 3,632; `Flood trace` 34
- `det_method`: `Semi-automatic extraction` 7,842; `Photo-interpretation` 783
- `dmg_src_name`: `Not Applicable` 4,959; `Sentinel-2` 1,719; `Sentinel-1` 766; `Pleiades-1A-1B` 749; `ICEYE` 432
- `value`: `<null>` 3,666; `Below 0.50` 2,727; `0.50 - 1.00` 976; `1.00 - 2.00` 574; `2.00 - 4.00` 398; `4.00 - 6.00` 284

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr799/emsr799-observed-event/emsr799-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR799](../README.md).
- AOI outlines: `aoi_number` joins [emsr799-analysis-extent](../emsr799-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR799' selects these rows.
