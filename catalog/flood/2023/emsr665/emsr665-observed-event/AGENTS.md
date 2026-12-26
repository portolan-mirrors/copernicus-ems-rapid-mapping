# emsr665-observed-event: agent guide

EMSR665, Flood in Bosnia and Herzegovina (Bosnia and Herzegovina), activated 2023-05-17. AOIs: 01 Prijedor, 02 Bihac.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR665_AOI01_DEL_PRODUCT_v1.zip`, `EMSR665_AOI02_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 339
- `product_type`: `DEL` 339
- `event_type`: `5-Flood` 339
- `obj_desc`: `Riverine flood` 207; `Flash flood` 132
- `notation`: `Flooded area` 339
- `det_method`: `Semi-automatic extraction` 207; `Photo-interpretation` 132
- `dmg_src_name`: `RADARSAT-2` 207; `COSMO-SkyMed` 132

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr665/emsr665-observed-event/emsr665-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR665](../README.md).
- AOI outlines: `aoi_number` joins [emsr665-analysis-extent](../emsr665-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR665' selects these rows.
