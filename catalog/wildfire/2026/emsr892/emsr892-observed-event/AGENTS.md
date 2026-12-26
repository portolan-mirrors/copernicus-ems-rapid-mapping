# emsr892-observed-event: agent guide

EMSR892, Wildfire in Andalusia, Spain (Spain), activated 2026-07-10. AOIs: 01 Los Gallardos.

Layers `observedEventA`, `observedEventP`, `observedEventL`, `previousObservedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR892_AOI01_DEL_MONIT01_v1.zip`, `EMSR892_AOI01_DEL_PRODUCT_v1.zip`, `EMSR892_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 3,150; `observedEventP` 34; `observedEventL` 19; `previousObservedEventA` 15
- `product_type`: `GRA` 1,800; `DEL` 1,418
- `event_type`: `8-Wildfire` 3,218
- `obj_desc`: `Forest Fire` 3,218
- `notation`: `Burnt area` 3,150; `Active Flames` 34; `Fire Fronts` 19; `Previous burnt area` 15
- `det_method`: `Semi-automatic extraction` 3,165; `Photo-interpretation` 53
- `dmg_src_name`: `Legion` 1,799; `WorldView-3` 1,351; `Sentinel-2` 66; `ESRI World Imagery` 2

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr892/emsr892-observed-event/emsr892-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR892](../README.md).
- AOI outlines: `aoi_number` joins [emsr892-analysis-extent](../emsr892-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR892' selects these rows.
