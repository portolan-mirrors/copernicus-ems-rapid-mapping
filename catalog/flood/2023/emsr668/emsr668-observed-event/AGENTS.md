# emsr668-observed-event: agent guide

EMSR668, Flood in Norway (Norway), activated 2023-05-22. AOIs: 01 Drammen, 02 Amot, 03 Honefoss, 04 Jordet, 05 Alta.

Layers `observedEventA`, `previousObservedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR668_AOI01_DEL_MONIT01_v1.zip`, `EMSR668_AOI01_DEL_PRODUCT_v2.zip`, `EMSR668_AOI02_DEL_MONIT01_v1.zip`, `EMSR668_AOI02_DEL_PRODUCT_v2.zip`, `EMSR668_AOI03_DEL_PRODUCT_v1.zip`, `EMSR668_AOI04_DEL_PRODUCT_v1.zip`, `EMSR668_AOI05_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 642; `previousObservedEventA` 159
- `product_type`: `DEL` 801
- `event_type`: `5-Flood` 801
- `obj_desc`: `Riverine flood` 801
- `notation`: `Flooded area` 642; `Previous flooded area` 159
- `det_method`: `Photo-interpretation` 463; `Semi-automatic extraction` 338
- `dmg_src_name`: `COSMO-SkyMed` 405; `RADARSAT-2` 251; `Sentinel-1` 145

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr668/emsr668-observed-event/emsr668-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR668](../README.md).
- AOI outlines: `aoi_number` joins [emsr668-analysis-extent](../emsr668-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR668' selects these rows.
