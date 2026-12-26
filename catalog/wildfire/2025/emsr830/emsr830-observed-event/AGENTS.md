# emsr830-observed-event: agent guide

EMSR830, Wildfire in Campania, Italy (Italy), activated 2025-08-09. AOIs: 01 Terzigno.

Layers `previousObservedEventA`, `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR830_AOI01_DEL_MONIT01_v1.zip`, `EMSR830_AOI01_DEL_MONIT02_v1.zip`, `EMSR830_AOI01_DEL_PRODUCT_v2.zip`, `EMSR830_AOI01_FEP_PRODUCT_v1.zip`, `EMSR830_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `previousObservedEventA` 777; `observedEventA` 464; `observedEventP` 74; `observedEventL` 12
- `product_type`: `GRA` 723; `DEL` 554; `FEP` 50
- `event_type`: `8-Wildfire` 1,327
- `obj_desc`: `Forest Fire` 1,327
- `notation`: `Previous burnt area` 777; `Burnt area` 464; `Active Flames` 74; `Fire Fronts` 12
- `det_method`: `Semi-automatic extraction` 1,241; `Photo-interpretation` 86
- `dmg_src_name`: `ESRI World Imagery` 777; `WorldView-3` 144; `Legion` 132; `WorldView-2` 125; `SPOT-6-7` 99; `Sentinel-2` 50

`notation` = `Previous burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr830/emsr830-observed-event/emsr830-observed-event.parquet')
WHERE "notation" = 'Previous burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR830](../README.md).
- AOI outlines: `aoi_number` joins [emsr830-analysis-extent](../emsr830-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR830' selects these rows.
