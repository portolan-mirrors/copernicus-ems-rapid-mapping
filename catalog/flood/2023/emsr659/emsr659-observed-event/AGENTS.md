# emsr659-observed-event: agent guide

EMSR659, Flood in Emilia-Romagna, Italy (Italy), activated 2023-05-03. AOIs: 01 Spazzate-Sassatelli, 02 Lamone-Faenza, 03 Bagnacavallo, 04 Idice-Molinella, 05 Modigliana, 06 Fontanelice, 07 Pianoro.

Layers `observedEventA`, `observedEventP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR659_AOI01_DEL_PRODUCT_v2.zip`, `EMSR659_AOI01_GRA_PRODUCT_v2.zip`, `EMSR659_AOI02_DEL_PRODUCT_v2.zip`, `EMSR659_AOI02_GRA_PRODUCT_v2.zip`, `EMSR659_AOI03_DEL_PRODUCT_v1.zip`, `EMSR659_AOI03_GRA_PRODUCT_v1.zip`, `EMSR659_AOI04_DEL_PRODUCT_v1.zip`, `EMSR659_AOI04_FEP_PRODUCT_v1.zip`, `EMSR659_AOI04_GRA_PRODUCT_v1.zip`, `EMSR659_AOI05_GRA_PRODUCT_v2.zip`, `EMSR659_AOI06_GRA_PRODUCT_v1.zip`, `EMSR659_AOI07_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 1,207; `observedEventP` 2
- `product_type`: `GRA` 800; `DEL` 408; `FEP` 1
- `event_type`: `5-Flood` 1,182; `<null>` 15; `6-Mass Movement` 12
- `obj_desc`: `Riverine flood` 1,181; `<null>` 15; `Landslide` 12; `Flash flood` 1
- `notation`: `Flooded area` 898; `Flood trace` 282; `<null>` 15; `Not Applicable` 12; `Dike breach` 2
- `det_method`: `Semi-automatic extraction` 960; `Photo-interpretation` 234; `<null>` 15
- `dmg_src_name`: `Aerial Imagery` 568; `Pleiades-1A-1B` 401; `PAZ-1` 224; `<null>` 15; `Sentinel-1` 1

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr659/emsr659-observed-event/emsr659-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR659](../README.md).
- AOI outlines: `aoi_number` joins [emsr659-analysis-extent](../emsr659-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR659' selects these rows.
