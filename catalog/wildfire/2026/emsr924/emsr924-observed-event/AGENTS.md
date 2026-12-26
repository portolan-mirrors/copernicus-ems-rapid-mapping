# emsr924-observed-event: agent guide

EMSR924, Wildfire in Friuli, Italy (Italy), activated 2026-08-16. AOIs: 01 Tolmezzo.

Layers `observedEventA`, `observedEventP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR924_AOI01_DEL_MONIT01_v1.zip`, `EMSR924_AOI01_DEL_PRODUCT_v2.zip`, `EMSR924_AOI01_FEP_PRODUCT_v1.zip`, `EMSR924_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 278; `observedEventP` 5
- `product_type`: `GRA` 186; `DEL` 79; `FEP` 18
- `event_type`: `8-Wildfire` 283
- `obj_desc`: `Forest Fire` 283
- `notation`: `Burnt area` 278; `Active Flames` 5
- `det_method`: `Semi-automatic extraction` 278; `Photo-interpretation` 5
- `dmg_src_name`: `Legion` 265; `Sentinel-2` 18

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr924/emsr924-observed-event/emsr924-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR924](../README.md).
- AOI outlines: `aoi_number` joins [emsr924-analysis-extent](../emsr924-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR924' selects these rows.
