# emsr750-observed-event: agent guide

EMSR750, Flood in Sudan (Sudan), activated 2024-08-27. AOIs: 01 Arbaat Dam, 02 Khor Maluqirm, 03 Eshnik District, 05 Port Sudan.

Layers `observedEventA`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR750_AOI01_GRA_PRODUCT_v1.zip`, `EMSR750_AOI02_GRA_MONIT01_v1.zip`, `EMSR750_AOI02_GRA_PRODUCT_v1.zip`, `EMSR750_AOI03_GRA_PRODUCT_v1.zip`, `EMSR750_AOI05_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 153; `observedEventL` 1
- `product_type`: `GRA` 154
- `event_type`: `5-Flood` 152; `7-Withdrawn water` 1; `998-Other` 1
- `obj_desc`: `Flash flood` 152; `Withdrawn water` 1; `Other` 1
- `notation`: `Flooded area` 84; `Flood trace` 68; `Withdrawn water` 1; `Traffic jam` 1
- `det_method`: `Photo-interpretation` 140; `Semi-automatic extraction` 14
- `dmg_src_name`: `Pleiades-1A-1B` 154

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr750/emsr750-observed-event/emsr750-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR750](../README.md).
- AOI outlines: `aoi_number` joins [emsr750-analysis-extent](../emsr750-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR750' selects these rows.
